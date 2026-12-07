import PDFKit
import Foundation
let args=Array(CommandLine.arguments.dropFirst())
let output=PDFDocument()
let documents=args.dropFirst().map { PDFDocument(url:URL(fileURLWithPath:$0))! }
for document in documents {
    for i in 0..<document.pageCount {
        output.insert(document.page(at:i)!.copy() as! PDFPage,at:output.pageCount)
    }
}
guard output.write(to:URL(fileURLWithPath:args[0])), let check=PDFDocument(url:URL(fileURLWithPath:args[0])), check.pageCount==output.pageCount else { fatalError("PDF write or count failed") }
print(check.pageCount)
