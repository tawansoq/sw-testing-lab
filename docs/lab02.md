
# Lab02: Basis Path Testing Armstrong Number

## 1. Program Description

Armstrong Number คือจำนวนที่มีค่าเท่ากับผลรวมของเลขแต่ละหลักยกกำลังด้วยจำนวนหลักทั้งหมดของตัวเลขนั้น

ตัวอย่าง:
- 153 = 1³ + 5³ + 3³ = 153
- 123 = 1³ + 2³ + 3³ = 36

โปรแกรมนี้รับจำนวนเต็มตั้งแต่ 0 ขึ้นไป เพื่อตรวจสอบว่าเป็น Armstrong Number หรือไม่

## 2. Cyclomatic Complexity V(G)

### Method 1: Number of Regions

Regions = 3

V(G) = 3

### Method 2: Predicate Nodes + 1

Predicate Nodes:
- Node 3: temp > 0
- Node 6: total == n

V(G) = 2 + 1 = 3

### Method 3: Edges - Nodes + 2

Edges (E) = 10

Nodes (N) = 9

V(G) = E - N + 2

V(G) = 10 - 9 + 2 = 3

### Summary

Cyclomatic Complexity V(G) = 3

## 3. Independent Paths

Path 1:
1 -> 2 -> 3(NO) -> 6(YES) -> 7 -> 9

Path 2:
1 -> 2 -> 3(YES) -> 4 -> 5 -> 3(NO) -> 6(YES) -> 7 -> 9

Path 3:
1 -> 2 -> 3(YES) -> 4 -> 5 -> 3(NO) -> 6(NO) -> 8 -> 9

## 4. Test Cases

| Test Case | Input | Expected Output |
|---|---|---|
| TC1 | 0 | Armstrong Number |
| TC2 | 153 | Armstrong Number |
| TC3 | 123 | Not Armstrong Number |

### Test Case Explanation

TC1:
Input = 0
The loop is not executed.
Total = 0, which equals n.
Output: Armstrong Number

TC2:
Input = 153
1³ + 5³ + 3³ = 153
Output: Armstrong Number

TC3:
Input = 123
1³ + 2³ + 3³ = 36
36 is not equal to 123.
Output: Not Armstrong Number

## 5. Conclusion

From the Basis Path Testing analysis:

- Nodes = 9
- Edges = 10
- Predicate Nodes = 2
- Regions = 3
- Cyclomatic Complexity V(G) = 3
- Independent Paths = 3
- Test Cases = 3

Therefore, the program has 3 independent paths for Basis Path Testing.
