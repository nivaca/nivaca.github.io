# frozen_string_literal: true

# Versalitas para las siglas (HTML, XSLT, TEI...) en todos los idiomas.
#
# Al terminar cada página, encierra las siglas de su texto en
# <span class="acronym">; la clase está en _sass/_base.scss. Las fuentes
# del sitio se escriben como siempre, con mayúsculas corrientes, y el
# texto que se copia o se busca las conserva.

module Acronyms
  # Elements whose content is never touched: code, scripts, the <head>.
  SKIPPED = "head|script|style|code|pre|kbd|samp|textarea|svg"

  # Un comentario, un elemento de los anteriores entero, o una etiqueta.
  MARKUP = %r{<!--.*?-->|<(?:#{SKIPPED})\b.*?</(?:#{SKIPPED})>|<(?:"[^"]*"|'[^']*'|[^>"'])*>}mi

  # Words in capitals that are not acronyms: names, labels of a program,
  # a guitar tuning, units, and the codes of the language menu.
  NOT_ACRONYMS = %w[
    README WORDS PATH INTERNET CLIP DADGAD KB MB GB EN ES LA ME
  ].freeze

  # Los números romanos se quedan en mayúsculas.
  ROMAN = /\AM*[XVI]+\z/

  # Two or more capitals, with or without figures (MP3, M4A, ODD2RNG). The
  # plural “s” stays outside; names such as macOS or PyMuPDF don't match.
  ACRONYM = %r{
    (?<![[:alnum:]_&])
    (?: PDF/[AEX]                     # las normas PDF/A, PDF/E y PDF/X
      | ID3(?=v\d)                    # ID3v2
      | (?=[A-Z0-9]*[A-Z][0-9]*[A-Z]) [A-Z][A-Z0-9]+
    )
    (?= s?(?![[:alnum:]_]) | (?<=ID3)v\d )
  }x

  def self.mark(html)
    out = +""
    pos = 0
    # Solo cambia el texto que queda entre una etiqueta y la siguiente.
    html.scan(MARKUP) do
      m = Regexp.last_match
      out << mark_text(html[pos...m.begin(0)]) << m[0]
      pos = m.end(0)
    end
    out << mark_text(html[pos..])
  end

  def self.mark_text(text)
    text.gsub(ACRONYM) do |word|
      next word if NOT_ACRONYMS.include?(word) || ROMAN.match?(word)

      %(<span class="acronym">#{word}</span>)
    end
  end
end

Jekyll::Hooks.register [:pages, :documents], :post_render do |doc|
  # The style sheets and the sitemap go through here too: only HTML counts.
  doc.output = Acronyms.mark(doc.output) if doc.output_ext == ".html"
end
