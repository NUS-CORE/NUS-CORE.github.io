# Counts papers per research theme from the `themes` field in _bibliography/papers.bib
# and exposes the result as site.data["theme_counts"], e.g. {"control" => 14, ...}.
# The homepage uses it to label and order the research-area tiles.
module CoreLab
  class ThemeCounts < Jekyll::Generator
    safe true
    priority :high

    def generate(site)
      path = File.join(site.source, "_bibliography", "papers.bib")
      counts = Hash.new(0)
      if File.exist?(path)
        File.read(path, encoding: "UTF-8").scan(/^\s*themes\s*=\s*\{([^}]*)\}/) do |(value)|
          value.split.uniq.each { |theme| counts[theme] += 1 }
        end
      end
      site.data["theme_counts"] = counts
    end
  end
end
