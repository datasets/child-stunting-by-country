# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'E'
import csv
L=lambda n:list(csv.DictReader(open('data/'+n)))
C={(r['country'],int(r['year'])):r for r in L('countries.csv')}; G={(r['region'],int(r['year'])):r for r in L('regions.csv')}
N=sorted({c for c,y in C}); Y=sorted({y for c,y in C}); a,z=Y[0],Y[-1]; p=lambda c,y,k='stunted_pct':float(C[c,y][k]); g=lambda r,y,k='stunted_pct':float(G[r,y][k])
print(len(N),'countries',a,z,'; world %',g('World',a),g('World',z),'million',[round(g('World',y,'stunted_thousands')/1000,1) for y in (a,z)],'; boys, girls %',g('World',z,'boys_stunted_pct'),g('World',z,'girls_stunted_pct'))
print('world % since 2018',[(y,g('World',y)) for y in Y if y>2017])
for c in ('India','China','Bangladesh','Burundi','Angola','Eritrea','Papua New Guinea'): print(c,[(y,p(c,y),p(c,y,'stunted_pct_low'),p(c,y,'stunted_pct_high')) for y in (a,2010,2012,z)])
print('India million',p('India',z,'stunted_thousands')/1000,'% of the world',round(100*p('India',z,'stunted_thousands')/g('World',z,'stunted_thousands'),1),'; most stunted children',sorted(((p(c,z,'stunted_thousands'),c) for c in N),reverse=True)[:3])
print('highest each year',{max(N,key=lambda c:p(c,y)) for y in Y},'; half or more',a,len([c for c in N if p(c,a)>=50]),z,[c for c in N if p(c,z)>=50])
print('top 15',[(c,p(c,z)) for c in sorted(N,key=lambda c:-p(c,z))[:16]],'; lowest',[(c,p(c,z)) for c in sorted(N,key=lambda c:p(c,z))[:3]])
for r in ('Asia','Africa'): print(r,'%',g(r,a),g(r,z),'million',[round(g(r,y,'stunted_thousands')/1000,1) for y in (a,z)],'change',round((g(r,z,'stunted_thousands')-g(r,a,'stunted_thousands'))/1000,1))
print('countries and years where girls are at or above boys (to one decimal)',[(k,r['boys_stunted_pct'],r['girls_stunted_pct']) for k,r in C.items() if float(r['girls_stunted_pct'])>=float(r['boys_stunted_pct'])])
print('income groups against the world, million',round(sum(g(r,z,'stunted_thousands') for r in ('Low income','Lower middle income','Upper middle income','High income'))/1000,1),'; Ethiopia and Venezuela',round((p('Ethiopia',z,'stunted_thousands')+p('Venezuela',z,'stunted_thousands'))/1000,1))
print('continents minus world, thousands',{y:round(sum(g(r,y,'stunted_thousands') for r in ('Africa','Asia','Europe','Latin America and the Caribbean','Northern America','Oceania'))-g('World',y,'stunted_thousands')) for y in (a,z)})
print('marked',sorted({c for (c,y),r in C.items() if r['note']}),'; not here',[c for c in ('France','Canada','Spain','Italy','Sweden','New Zealand') if c not in N])
E
```

Printed on 23 December 2026:

```
162 countries 2000 2024 ; world % 33.2 23.2 million [206.9, 150.0] ; boys, girls % 24.5 22.0
world % since 2018 [(2018, 23.0), (2019, 22.6), (2020, 22.4), (2021, 22.4), (2022, 22.7), (2023, 22.9), (2024, 23.2)]
India [(2000, 50.0, 47.7, 52.4), (2010, 43.8, 41.4, 46.3), (2012, 41.7, 39.5, 43.8), (2024, 32.9, 29.4, 36.6)]
China [(2000, 20.0, 18.9, 21.0), (2010, 8.8, 8.2, 9.4), (2012, 7.5, 7.0, 8.0), (2024, 4.5, 3.4, 5.9)]
Bangladesh [(2000, 54.9, 53.6, 56.2), (2010, 41.3, 40.3, 42.4), (2012, 38.3, 37.4, 39.2), (2024, 25.1, 23.0, 27.3)]
Burundi [(2000, 63.0, 60.0, 65.8), (2010, 56.8, 54.8, 58.8), (2012, 55.4, 53.5, 57.2), (2024, 55.3, 53.5, 56.9)]
Angola [(2000, 47.5, 44.2, 50.8), (2010, 30.8, 28.4, 33.3), (2012, 31.4, 29.2, 33.7), (2024, 47.7, 39.4, 56.1)]
Eritrea [(2000, 43.4, 40.6, 46.1), (2010, 51.3, 48.3, 54.4), (2012, 51.5, 47.7, 55.3), (2024, 48.0, 34.3, 61.9)]
Papua New Guinea [(2000, 37.1, 30.2, 44.6), (2010, 47.3, 44.3, 50.4), (2012, 47.7, 43.6, 51.9), (2024, 47.6, 33.5, 62.1)]
India million 37.401 % of the world 24.9 ; most stunted children [(37401.0, 'India'), (11438.1, 'Nigeria'), (10739.4, 'Pakistan')]
highest each year {'Burundi'} ; half or more 2000 15 2024 ['Burundi']
top 15 [('Burundi', 55.3), ('Niger', 48.3), ('Eritrea', 48.0), ('Angola', 47.7), ('Papua New Guinea', 47.6), ('Yemen', 47.4), ('Timor-Leste', 45.4), ('Guatemala', 44.6), ('DR Congo', 44.1), ('Afghanistan', 42.0), ('Central African Republic', 38.9), ('Madagascar', 38.4), ('Mozambique', 37.0), ('Ethiopia', 35.5), ('Sudan', 35.4), ('Lesotho', 35.0)] ; lowest [('Poland', 1.0), ('Belarus', 1.1), ('Estonia', 1.3)]
Asia % 37.1 23.4 million [137.8, 76.7] change -61.1
Africa % 40.8 30.3 million [55.7, 64.8] change 9.1
countries and years where girls are at or above boys (to one decimal) []
income groups against the world, million 142.9 ; Ethiopia and Venezuela 7.1
continents minus world, thousands {2000: 99, 2024: 70}
marked ['Bahrain', 'Mauritius'] ; not here ['France', 'Canada', 'Spain', 'Italy', 'Sweden', 'New Zealand']
```

Not from the data files:

- Cross-checks on 23 December 2026: all 4,050 country figures match both the copy at WHO (Global Health Observatory, NUTSTUNTINGPREV, shares and ranges) and the one at the World Bank (SH.STA.STNT.ME.ZS, shares only) to within rounding (0.1 points). WHO labels its copy "UNICEF/WHO/World Bank Joint Malnutrition Estimates, 2025 Edition". WHO's world figures are 33.1% in 2000, 22.4% (22.0 to 22.8) in 2020 and 2021 and 23.2% (22.6 to 23.8) in 2024.
- Surveys: UNICEF's list of survey results (NT_ANT_HAZ_NE2, same database) has 2015 as the newest for Angola (the 2015-2016 survey, 37.6%), and 2010 for Eritrea (52.5%) and Papua New Guinea (the 2009-2010 survey, 49.5%).
- "About 2%" of well-fed children: 2.3% of a normal distribution lies more than two standard deviations below the middle.
- Release timing: WHO's metadata for the indicator says the group "releases country, regional and worldwide estimates at the end of March of uneven years".
- 150.2 million: WHO's page on the joint estimates. UNICEF's database works out its world and regional rows itself, with the country groupings of April 2026.
- India's 2000 estimate is 50.05% before rounding, so it counts among the 15 countries at half or more.
- The 2025 joint report's licence, CC BY-NC-SA 3.0 IGO, is from its record in WHO's library (https://iris.who.int/handle/10665/381846).
- Licence: UNICEF's entries on the Humanitarian Data Exchange have `license_title` "CC BY 3.0 IGO" (https://data.humdata.org/api/3/action/package_show?id=unicef-nt-ant-haz-ne2-mod) and link to the same download addresses. The World Bank gives "CC BY-4.0" for its copy of the shares.
