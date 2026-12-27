// The level editor writes this file. # wall, D door (needs the key), S start, N old man, L lamp, K key, B boat, ~ deep water (only with the lamp). One entry for each level: the map and the steps of its story, in order.
module.exports = [
  { name: "village", steps: ["talk", "lamp", "key", "door", "boat"], map: `
##########################
#S....#..K..#......#.....#
#.....#.....#......#.....#
#..N.....L..D............#
#.....#.....#......#..B..#
##########################` },
  { name: "marsh", steps: ["lamp", "talk", "key", "door", "boat"], map: `
##########################
#L...#....~~~....#.......#
#....#....~~~....#...N...#
#S........~~~............#
#....#....~~~....#####D###
#....#..K.~~~....#......B#
##########################` },
];
