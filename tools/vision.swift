// Local OCR. Accept image paths and write one JSON object per line.
// Pass --box X,Y,W,H for a small region of a normally oriented raster.
// Bounds in output refer to the displayed original, normalized from top left.
import Foundation
import Vision
import ImageIO
import CoreGraphics

enum Failure: Error { case unreadable, invalidBox, conversion, orientation }

func emit(_ record: [String:Any]) throws {
    let json = try JSONSerialization.data(withJSONObject: record, options: [.sortedKeys, .withoutEscapingSlashes])
    FileHandle.standardOutput.write(json + Data([10]))
}

func parseBox(_ s: String) throws -> CGRect {
    let tokens = s.split(separator: ",", omittingEmptySubsequences:false)
    let v = tokens.compactMap { Int($0) }
    guard tokens.count == 4, v.count == 4, v.allSatisfy({ (0...100000).contains($0) }),
          v[2] > 0, v[3] > 0 else { throw Failure.invalidBox }
    return CGRect(x:v[0], y:v[1], width:v[2], height:v[3])
}

func run(_ path: String, _ box: CGRect?, _ scale: Int) throws {
    let url = URL(fileURLWithPath:path)
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    req.minimumTextHeight = 0.003
    req.recognitionLanguages = ["en-US", "de-DE"]
    var offset = CGRect(x:0, y:0, width:1, height:1)
    if box == nil && scale == 1 {
        try VNImageRequestHandler(url:url, options:[:]).perform([req])
    } else {
        guard let source = CGImageSourceCreateWithURL(url as CFURL, nil),
              let props = CGImageSourceCopyPropertiesAtIndex(source, 0, nil) as? [CFString:Any],
              let w = props[kCGImagePropertyPixelWidth] as? Int,
              let h = props[kCGImagePropertyPixelHeight] as? Int,
              w>0, h>0, h<=50000000/w else {throw Failure.unreadable}
        guard (props[kCGImagePropertyOrientation] as? Int ?? 1) == 1 else {throw Failure.orientation}
        let full = CGRect(x:0,y:0,width:w,height:h)
        let rect = box ?? full
        guard full.contains(rect), rect.width*rect.height*CGFloat(scale*scale) <= 32000000 else {throw Failure.invalidBox}
        guard let cg = CGImageSourceCreateImageAtIndex(source, 0, nil),
              let piece = cg.cropping(to:rect) else {throw Failure.conversion}
        offset = CGRect(x:rect.minX/full.width, y:rect.minY/full.height,
                        width:rect.width/full.width, height:rect.height/full.height)
        let width = piece.width*scale, height = piece.height*scale
        guard let ctx = CGContext(data:nil,width:width,height:height,bitsPerComponent:8,bytesPerRow:0,
              space:CGColorSpaceCreateDeviceRGB(),bitmapInfo:CGImageAlphaInfo.noneSkipLast.rawValue)
              else {throw Failure.conversion}
        ctx.interpolationQuality = .high
        ctx.draw(piece, in:CGRect(x:0, y:0, width:width, height:height))
        guard let raster = ctx.makeImage() else {throw Failure.conversion}
        try VNImageRequestHandler(cgImage:raster, options:[:]).perform([req])
    }
    let lines = (req.results ?? []).compactMap { obs -> [String:Any]? in
        guard let text = obs.topCandidates(1).first else { return nil }
        let b = obs.boundingBox
        let box = [offset.minX + offset.width*b.minX, offset.minY + offset.height*(1.0-b.maxY),
                   offset.width*b.width, offset.height*b.height]
        return ["text": text.string, "confidence": text.confidence, "box":box]
    }
    try emit(["path":path, "revision":req.revision, "lines":lines, "scale":scale,
              "region":[offset.minX,offset.minY,offset.width,offset.height]])
}

var args = Array(CommandLine.arguments.dropFirst())
var region:CGRect?
var factor = 1
while let first = args.first, first.hasPrefix("--") {
    args.removeFirst()
    if first == "--" {break}
    guard let arg=args.first else {exit(2)}
    switch first {
        case "--box":
            guard let box = try? parseBox(arg) else {exit(2)}
            region = box
        case "--scale":
            guard let scale = Int(arg), (1...8).contains(scale) else {exit(2)}
            factor = scale
        default: exit(2)
    }
    args.removeFirst()
}
guard !args.isEmpty else {exit(2)}
var failed = false
for path in args {
    autoreleasepool {
        do {try run(path, region, factor)}
        catch {
            failed = true
            try? emit(["path":path, "error": String(describing:error)])
        }
    }
}
if failed {exit(1)}
