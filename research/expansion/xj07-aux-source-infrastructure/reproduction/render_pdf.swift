import Foundation
import PDFKit
import AppKit

let args = Array(CommandLine.arguments.dropFirst())
let source = URL(fileURLWithPath: args[0])
guard let pdf = PDFDocument(url: source) else { fatalError("Cannot open PDF") }
print("Pages: \(pdf.pageCount)")
if args.count > 2 {
    let out = URL(fileURLWithPath: args[1], isDirectory: true)
    try FileManager.default.createDirectory(at: out, withIntermediateDirectories: true)
    let width = Double(args[2])!
    for p in args.dropFirst(3).compactMap(Int.init) {
        guard let page = pdf.page(at: p-1) else { fatalError("Invalid page \(p)") }
        let box = page.bounds(for: .mediaBox)
        let image = page.thumbnail(of: NSSize(width: width, height: width * box.height / box.width), for: .mediaBox)
        guard let tiff = image.tiffRepresentation, let bitmap = NSBitmapImageRep(data:tiff),
             let png = bitmap.representation(using:.png, properties:[:]) else { fatalError("Cannot render page \(p)") }
        try png.write(to: out.appendingPathComponent("\(p).png"))
    }
}
