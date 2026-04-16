a, b, x, y = gets.split.map(&:to_i)
p (a + b + x + y) * 2 - [[a, x].min, [b, y].min].max * 2