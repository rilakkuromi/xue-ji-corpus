import Foundation
import Vision
import AppKit

let input = URL(fileURLWithPath: CommandLine.arguments[1])
let fm = FileManager.default
let files = try fm.contentsOfDirectory(at: input, includingPropertiesForKeys: nil).sorted { $0.path < $1.path }
for url in files.prefix(Int(CommandLine.arguments[2]) ?? 124) {
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.recognitionLanguages = ["zh-Hant", "ja"]
    req.usesLanguageCorrection = false
    try VNImageRequestHandler(url: url).perform([req])
    let rows = (req.results ?? []).compactMap { obs -> [Any]? in
        guard let text = obs.topCandidates(1).first?.string else { return nil }
        return [text, obs.boundingBox.minX, obs.boundingBox.minY, obs.boundingBox.width, obs.boundingBox.height]
    }
    let bytes = try JSONSerialization.data(withJSONObject: ["name": url.lastPathComponent, "rows": rows])
    print(String(decoding: bytes, as: UTF8.self))
}
