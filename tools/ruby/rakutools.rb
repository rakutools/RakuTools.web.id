#!/usr/bin/env ruby
# RakuTools Ruby CLI — https://rakutools.web.id
names=%w[Statistics Reverse Uppercase Lowercase Slugify Palindrome Sort-lines Dedupe-lines ROT13 Frequency]
puts "\e[32mRakuTools Ruby Toolkit\e[0m | https://rakutools.web.id"
names.each_with_index{|x,i|puts "#{i+1}. #{x}"}
print "Select (1-10): "; n=STDIN.gets.to_i
exit puts("Invalid selection") unless (1..10).include?(n)
print "Input text: "; s=STDIN.gets&.chomp || ""; x=s.gsub(/\s/,"").downcase
r=case n
when 1 then "Characters: #{s.length}\nWords: #{s.split.size}\nLines: #{s.lines.size}\nBytes: #{s.bytesize}"
when 2 then s.reverse
when 3 then s.upcase
when 4 then s.downcase
when 5 then s.downcase.gsub(/[^a-z0-9]+/,"-").gsub(/\A-|-\z/,"")
when 6 then x==x.reverse ? "Palindrome" : "Not a palindrome"
when 7 then s.lines.sort.join
when 8 then s.lines.uniq.join
when 9 then s.tr("A-Za-z","N-ZA-Mn-za-m")
when 10 then s.chars.tally.sort.map{|c,k|"#{c}: #{k}"}.join("\n")
end
puts "\e[33mResult:\e[0m\n#{r}"
