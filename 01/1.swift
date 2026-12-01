import Foundation

let inputPath = CommandLine.arguments.dropFirst().first ?? "input.txt"
let content = try String(contentsOfFile: inputPath, encoding: .utf8)
let lines = content.split(separator: "\n")

var freqs: [UInt: UInt] = [:]
for id in lines {
    freqs[UInt(id)!, default: 0] += 1
}

let id_freqs = freqs.sorted(by: { $0.value > $1.value })
let ids = id_freqs.map({ $0.key })

var r = ids.prefix(3).reduce(1, { $0 * $1 })
print(r)

r = ids.suffix(3).reduce(1, { $0 * $1 })
print(r)
