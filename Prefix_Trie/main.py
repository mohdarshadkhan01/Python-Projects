from trie import Trie

trie = Trie()
trie.insert("apple")
trie.search("apple")
trie.search("app")
trie.starts_with("app")
trie.insert("app")
trie.search("app")
