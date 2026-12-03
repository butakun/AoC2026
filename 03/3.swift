import Foundation

let inputPath = CommandLine.arguments.dropFirst().first ?? "input.txt"
let content = inputPath.hasSuffix(".txt") ? try String(contentsOfFile: inputPath, encoding: .utf8) : inputPath

var forest: [[Bool]] = []
for line in content.split(separator: "\n") {
    let row = line.map { $0 == "#" }
    forest.append(row)
}

let (idim, jdim) = (forest.count, forest[0].count)
assert(idim == jdim)

print(forest, idim, jdim)

var count = 0
for itl in 0..<idim {
    for jtl in 0..<jdim {
        if !forest[itl][jtl] {
            continue
        }
        for itr in itl..<idim {
            for jtr in jtl+1..<jdim {
                if !forest[itr][jtr] {
                    continue
                }

                let di = itr - itl
                let dj = jtr - jtl

                let ibl = itl + dj
                let jbl = jtl - di
                if ibl < 0 || ibl >= idim || jbl < 0 || jbl >= jdim {
                    continue
                }
                if !forest[ibl][jbl] {
                    continue
                }

                let ibr = ibl + di
                let jbr = jbl + dj
                if ibr < 0 || ibr >= idim || jbr < 0 || jbr >= jdim {
                    continue
                }
                if !forest[ibr][jbr] {
                    continue
                }

                print("\(itl),\(jtl) - \(itr),\(jtr) - \(ibl),\(jbl) - \(ibr),\(jbr)")
                count += 1
            }
        }
    }
}

print(count)
