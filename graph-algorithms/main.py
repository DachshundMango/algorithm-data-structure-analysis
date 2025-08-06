class UnionFind:

	def __init__(self, size: int):
		self.parent = list(range(size))
		self.seniority = [0] * size

	def find(self, i: int) -> int:
		if self.parent[i] == i:
			return i
		else:
			leader_i = self.find(self.parent[i])
			self.parent[i] = leader_i
			return leader_i

	def link(self, i: int, j: int) -> None:
		if i == j:
			return

		if self.seniority[i] < self.seniority[j]:
			self.parent[i] = j
		else:
			self.parent[j] = i
			if self.seniority[i] == self.seniority[j]:
				self.seniority[i] += 1

	def union(self, i: int, j: int) -> bool:

		leader_i = self.find(i)
		leader_j = self.find(j)

		if leader_i == leader_j:
			return False
		else:
			self.link(leader_i, leader_j)
			return True

class CountryGraph:
    
	def __init__(self, country: list, build: list, destroy: list):
		self.country = country
		self.build = build
		self.destroy = destroy
		self.size = len(country)
		self.unionfind = UnionFind(self.size)
		self.destroy_cost = self.destroy_kruskal_algorithm()
		self.build_cost = self.build_kruskal_algorithm()
		self.total_cost = self.build_cost + self.destroy_cost
	
	def destroy_kruskal_algorithm(self) -> int:
		
		destroy_cost = 0
		destroy_edges = []

		for i in range(self.size):
			for j in range(i+1, self.size):
				if self.country[i][j] == 1:
					destroy_edges.append((self.destroy[i][j], i, j))
		
		destroy_edges.sort(reverse=True)

		for cost, i, j in destroy_edges:
			if not self.unionfind.union(i, j):
				destroy_cost += cost

		return destroy_cost

	def build_kruskal_algorithm(self) -> int:

		build_cost = 0
		build_edges = []

		for i in range(self.size):
			for j in range(i+1, self.size):
				if self.country[i][j] == 0:
					build_edges.append((self.build[i][j], i, j))

		build_edges.sort()

		for cost, i, j in build_edges:
			if self.unionfind.union(i, j):
				build_cost += cost

		return build_cost

def get_cost(alphabet: str) -> int:

	cost = 0

	cost = ord(alphabet) - ord('A') if alphabet.isupper() else ord(alphabet) - ord('a') + 26

	return cost

def parse_commands(line):

	country_line, build_line, destroy_line = line.split()

	country_list = country_line.split(',')
	build_list = build_line.split(',')
	destroy_list = destroy_line.split(',')

	country_rows = []

	for roads in country_list:
		row = []
		for road in roads:
			row.append(int(road))
		country_rows.append(row)	

	country = country_rows

	build_rows = []

	for costs in build_list:
		row = []
		for alphabet in costs:	
			row.append(get_cost(alphabet))
		build_rows.append(row)

	build = build_rows

	destroy_rows = []

	for costs in destroy_list:
		row = []
		for alphabet in costs:
			row.append(get_cost(alphabet))
		destroy_rows.append(row)
	
	destroy = destroy_rows

	return country, build, destroy

def main():

	country, build, destroy = parse_commands(input().strip())

	country_graph = CountryGraph(country, build, destroy)
	print(country_graph.total_cost)

if __name__ == '__main__':
    main()