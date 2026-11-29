# HashMap Internals: The Complete Guide (code)

The code behind every output in the Java.in60sec video **HashMap Internals: The Complete Guide**. Each file matches one chapter.

## Run it (JDK 21)

```
cd L1-hashmap
javac -d out *.java
java --add-opens java.base/java.util=ALL-UNNAMED -cp out Ch06Treeify
```

`--add-opens` lets `Peek.java` read HashMap's private `table` and `threshold` fields, so you can see the capacity and whether a bucket is a `Node` chain or a `TreeNode`. Normal code never needs this.

## Chapters and real output

### 0:00 Two keys, one hashCode: `Ch00Hook.java`

```
"Aa".hashCode() = 2112
"BB".hashCode() = 2112
```

### 1:07 From key to bucket: `Ch02Bucket.java`

```
h = 93029210
s = 93030097
i = 1
s % 16 = 1  (same as s & 15, because 16 is a power of two)
65536 & 15 = 0, 131072 & 15 = 0
with spread: 1, 2
```

### 2:04 What put() really does: `Ch03Put.java`

```
table before put = null
put first = null
length 16, threshold 12
put again = 1  (the old value)
"apple" is in bucket 1
```

### 2:46 Collisions: `Ch04Collide.java`

```
Aa index = 0, BB index = 0
get(Aa) = 1, get(BB) = 2
```

### 3:42 Resizing: `Ch05Resize.java`

```
12 entries: capacity 16, threshold 12
13 entries: capacity 32, threshold 24
5: bucket 5 in 16, bucket 5 in 32  (hash & 16 = 0)
21: bucket 5 in 16, bucket 21 in 32  (hash & 16 = 16)
37: bucket 5 in 16, bucket 5 in 32  (hash & 16 = 0)
newHashMap(1000): capacity 2048, threshold 1536
```

### 4:29 Treeify: chain to red-black tree: `Ch06Treeify.java`

```
16 keys like [AaAaAaAa, AaAaAaBB, AaAaBBAa], all hashCode -540425984
8 keys: capacity 16, bucket is a Node
9 keys: capacity 32, bucket is a Node
capacity 64, 9 keys: bucket is a TreeNode
```

### 5:24 Three traps: `Ch07Traps.java`

```
null key: hash 0, get(null) = x
[1] hashCode 32 -> bucket 0
[1, 2] hashCode 994 -> bucket 2
get = null, containsKey = false, size = 1
```

Output recorded on OpenJDK 21.0.13. `HashMap.newHashMap()` needs Java 19 or newer.
