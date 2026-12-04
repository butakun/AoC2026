import Foundation

func readInput(from path: String) throws -> [String] {
    let contents = try String(contentsOfFile: path, encoding: .utf8)
    return contents.split(separator: "\n").map { String($0) }
}

func check(code: [Character], pattern: String) -> (Bool, String) {
    var pat = Array(pattern)
    var ip = 0
    for c in code {
        if c == "?" {
            //
        } else if c == pat[ip] {
            //
        } else if pat[ip] == "?" {
            pat[ip] = c
        } else {
            return (false, String(pat))
        }

        ip += 1
        if ip == pat.count {
            ip = 0
        }
    }
    return (true, String(pat))
}

func send(code: String) -> String {
    print("code=\(code)")
    let code_ = Array(code)

    var pat = "?"
    while true {
        let (ok, pat_) = check(code: code_, pattern: pat)
        if ok {
            pat = pat_
            break
        }
        pat += "?"
    }

    print("found \(pat)")
    return pat
}

let inputPath = CommandLine.arguments.dropFirst().first ?? "input.txt"
let codes = try readInput(from: inputPath)

var result = 0
for code in codes {
    let pat = send(code: code)
    result += pat.count
}
print("result = \(result)")

let code = codes.joined(separator: "")
result = send(code: code).count
print("result = \(result)")
