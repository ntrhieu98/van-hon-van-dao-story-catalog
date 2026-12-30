import Foundation
import ImageIO

let input = URL(fileURLWithPath: CommandLine.arguments[1])
let output = URL(fileURLWithPath: CommandLine.arguments[2])
for speed in [1, 4] {
    let file = output.appendingPathComponent("map-90-1x\(speed).gif")
    let encoder = CGImageDestinationCreateWithURL(file as CFURL, "com.compuserve.gif" as CFString, 32, nil)!
    let options = [kCGImagePropertyGIFDictionary: [kCGImagePropertyGIFLoopCount: 0]] as CFDictionary
    CGImageDestinationSetProperties(encoder, options)
    for i in 0..<32 {
        let source = CGImageSourceCreateWithURL(input.appendingPathComponent("\(i).png") as CFURL, nil)!
        let timing = [kCGImagePropertyGIFDictionary: [kCGImagePropertyGIFDelayTime: 0.08 * Double(speed)]] as CFDictionary
        CGImageDestinationAddImageFromSource(encoder, source, 0, timing)
    }
    precondition(CGImageDestinationFinalize(encoder))
}
