import Foundation

func buildOps(from buttons: [String]) throws -> [(button: String, op: (Int) -> Int)] {
    var ops: [(button: String, op: (Int) -> Int)] = []
    for b in buttons {
        var op: ((Int) -> Int)
        if b.count == 1 && b.first?.isNumber == true {
            let bInt = Int(b)!
            let bStr = b
            op = { [bInt, bStr] in
                    $0 == 0 ? bInt : Int(String($0) + bStr)! }
        } else if b.first == "*" {
            let bInt = Int(b.dropFirst())!
            op = { [bInt] in $0 * bInt }
        } else if b.first == "/" {
            let bInt = Int(b.dropFirst())!
            op = { [bInt] in $0 / bInt }
        } else if b.dropFirst().prefix(2) == "->" {
            let s = b.first!
            let d = b.last!
            op = { [s, d] in
                    Int(String($0).replacingOccurrences(of: String(s), with: String(d)))! }
        } else if b == "oct" {
            op = { Int(String($0, radix: 8))! }
        } else if b == "bksp" {
            op = { $0 < 10 ? 0 : Int(String($0).dropLast())! }
        } else {
            continue
        }
        ops.append((button: b, op: op))
    }
    return ops
}

struct Node {
    var value: Int
    var count: Int
}

func tree(ops: [(button: String, op: (Int) -> Int)], isValidAndLeaf: (Node) -> (Bool, Bool)) -> Set<Int> {
    var visited: Set<Int> = []
    let root = Node(value: 0, count: 0)
    var Q = [root]

    while !Q.isEmpty {
        let u = Q.removeFirst()
        for op in ops {
            let newValue = op.op(u.value)
            if visited.contains(newValue) {
                continue
            }

            let newNode = Node(value: newValue, count: u.count + 1)
            let (isValid, isLeaf) = isValidAndLeaf(newNode)
            if isValid {
                if !isLeaf {
                    Q.append(newNode)
                }
                visited.insert(newNode.value)
            }
        }
    }

    return visited
}

let inputPath = CommandLine.arguments.dropFirst().first ?? "input.txt"
let line = try String(contentsOfFile: inputPath, encoding: .utf8)
let buttons = line.split(separator: " ").map {
    $0.trimmingCharacters(
        in: CharacterSet.whitespacesAndNewlines.union(CharacterSet(charactersIn: "[]"))
        )
}

print(line)
print(buttons)

let ops = try buildOps(from: buttons)
print(ops)

var visited: Set<Int>
visited = tree(ops: ops, isValidAndLeaf: { ($0.count <= 3, $0.count == 0)})
print(visited.reduce(0, +))

visited = tree(ops: ops, isValidAndLeaf: { ($0.value < 10000, false)})
print(visited.reduce(0, +))
