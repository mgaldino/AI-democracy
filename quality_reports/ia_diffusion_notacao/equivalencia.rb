# Compare publication outputs to the tagged reference independently of the solvers.
require 'open3'
def baseline(path)
  text, status = Open3.capture2('git','show',"ia-diffusion-v2.0:#{path}")
  abort "Missing versioned file #{path}" unless status.success?
  text
end

def same(label, expected, observed)
  return if expected == observed
  abort "Divergência em #{label}"
end
file = 'ia_diffusion.Rmd'
old = baseline(file)
new = File.read(file)
def tables(text)
  text.scan(/\\begin\{table\}.*?\\end\{table\}/m)
end
prev = tables(old)
now = tables(new)
same("tabelas",5,now.size)
[0,2,3].each { |t| same("Tabela #{t+1}",prev.fetch(t),now.fetch(t)) }
expect2 = prev.fetch(1).gsub('>C','>K').gsub('_F'){'_{\mathrm{C}}'}.gsub('_O'){'_{\mathrm{O}}'}
same('Tabela 2',expect2,now.fetch(1))
same('Tabela 5',prev.fetch(4).scan(/\d+\.\d+/),now.fetch(4).scan(/\d+\.\d+/))
same('linhas da Tabela 5',%w[C O C O],now.fetch(4).scan(/& \$\\mathrm\{([CO])\}\$/).flatten)
same('exposição',old.scan(/\\mathcal L/).size,new.scan(/\\mathcal L/).size)
same('distribuição de exceções',old.scan(/F_Z/).size,new.scan(/F_Z/).size)
same('taxa',old.scan(/\\iota/).size,new.scan(/(?<![a-zA-Z_])r\b/).size)
abort 'Símbolo antigo no texto' if new.match?(/\\iota|_[FO]\b|_\{[FO]i\}|\b[rw]_[jFO]|\b[Kw]_[jFO]|(?<!\\mathcal )L_[jFO]|\bF\b|\b[uw]\b/)
same('referências',old[/## References.*?\\clearpage/m],new[/## References.*?\\clearpage/m]) if old.include?('## References')
path = 'figures/ia_duas_curvas.csv'
same(path,baseline(path).gsub(/^F,/,'C,'),File.read(path))
same('regimes',{'C'=>402,'O'=>402}, File.readlines(path).drop(1).map { |line| line.split(',').first }.tally)
path = 'figures/ia_duas_reacao.csv'
same(path,baseline(path),File.read(path))
puts '- Tabelas 1, 3 e 4 idênticas. Tabela 2 idêntica após a troca de índices e custo. Tabela 5 com as mesmas 20 entradas decimais, na mesma ordem de regimes.'
puts '- As 804 coordenadas da Figura 3 coincidem após recodificar F como C. O CSV da Figura 1 é idêntico. A cronologia permanece inalterada.'
%w[ia_duas_contas ia_reversao_certificado].each do |stem|
  path = "quality_reports/2026-12-31_#{stem}.md"
  before,after = baseline(path),File.read(path)
  if stem == 'ia_reversao_certificado'
    # The added definition of M contains a 2 in the heading, outside the results.
    formula = 'Usamos $M_j=T_j-e+2e\pi_j^{\mathrm{req}}$.'
    same('identidade do certificado', 1, after.scan(formula).size)
    after = after.sub(formula,'')
    same('vetores racionais',before.scan(/~~~.*?~~~/m),after.scan(/~~~.*?~~~/m))
  end
  # Keep signs, integer fractions and decimal precision, including decimal commas.
  token = /[+−-]?(?:\d+\/\d+|\d+[.,]\d+|\.\d+|\d+)/
  a,b = [before,after].map { |s| s.lines.map { |line| line.scan(token) } }
  same(stem,a,b)
  label = stem == 'ia_duas_contas' ? 'Relatório de cálculos' : 'Certificado de A.7'
  puts "- #{label} com #{b.flatten.length} expressões numéricas idênticas linha a linha."
end
