import Foundation

struct Program {
    var steps: [Character: [Character: Int]] = [:]

    init(colors: String) {
        let colors2 = colors + colors
        for (i, c1) in colors.enumerated() {
            for c2 in colors {
                let s = colors2.dropFirst(i + 1)
                let d = s.distance(from: s.startIndex, to: s.firstIndex(of: c2)!) + 1
                steps[c1, default: [:]][c2] = d
            }
        }
    }

    func distance(from: Character, to: Character) -> Int {
        return steps[from]![to]!
    }

    func totalDistance(instructions: String) -> Int {
        var total = 0
        var current: Character = "r"
        for c in instructions {
            total += distance(from: current, to: c)
            current = c
        }
        return total
    }
}

let inputPath = CommandLine.arguments.dropFirst().first ?? "input.txt"
var instructions = inputPath.hasSuffix(".txt") ? try String(contentsOfFile: inputPath, encoding: .utf8) : inputPath

if instructions.last?.isNewline == true {
    instructions.removeLast()
}

let program = Program(colors: "roygbv")

let distance = program.totalDistance(instructions: instructions)
print(program.totalDistance(instructions: instructions), instructions)

var best = ""
for char in "rvbgyo" {
    let count = instructions.count { $0 == char }
    best += String(repeating: char, count: count)
}
print(program.totalDistance(instructions: best), best)
