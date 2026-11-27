-- (1a) select avg(Population) from country;
-- (1b) select Name, Population from country;
-- (1c) select Name, Population from country where Population > (select avg(Population) from country);
-- (1d) theorical question answered on the doc.
-- (1e) select Name, Population from country where Population < (select avg(Population) from country);
-- (1f) select Continent from country where Name = 'Canada';
-- (1g) select Name from country where Continent = (select Continent from country where Name = 'Canada');
-- (1h) theorical question answered on the doc.
-- (1i) select Name from country where Continent = (select Continent from country where Name = 'Canada') or continent = (select Continent from country where Name = 'China');
-- (1j) theorical question answered on the doc.alter
/* ====== */
-- (2a) select Name, CountryCode, Population from city where Population > 1000000;
-- (2b) select Name from country;
-- (2c) theorical question answered on the doc.
-- (2d) theorical question answered on the doc.
-- (2e) select city.Name, country.Name as Country, city.Population from city inner join country on city.CountryCode = country.code where city.Population > 1000000;
-- (2f) select Name, CountryCode, Population from city where Population > 1000000 and CountryCode in (select Code from country where Code = city.CountryCode);
-- (2g) select CountryCode from countrylanguage where Language = 'English';
-- (2h) select CountryCode from countrylanguage where Language = 'English' and IsOfficial = 'T';
-- (2i) select Name from country where Code in (select CountryCode from countrylanguage where Language = 'English' and IsOfficial = 'T');
/* ===== */
-- (3a)
/*SELECT name,countrycode,population,avg(population)
FROM city
WHERE population > (SELECT avg(population) FROM city)*/
-- (3b) select Name, CountryCode, Population, (select avg(Population) from city) as averagePopulation from city where Population > (select avg(Population) from city);
/* ===== */
-- (4a) select max(Population) from city;
-- (4b) select Name, Population from city where Population < (select max(Population) from city);
-- (4c) select Name, Population from city where Population < (select max(Population) from city) order by Population desc;
-- (4d)
/* select name, population
from (select Name, Population from city where Population < (select max(Population) from city) order by Population desc); */
-- (4e) theorical question answered on the doc.
-- (4f) theorical question answered on the doc.
-- (4g) select name, population from (select Name, Population from city where Population < (select max(Population) from city) order by Population desc) as t1 limit 1;
-- (4h) theorical question answered on the doc.
-- (4i)
/* SELECT name, population
FROM city
ORDER BY population DESC; */
/* ===== */
-- (5a) select avg(Population) from city;
-- (5b) select CountryCode, max(Population) as MaxCityPop from city group by CountryCode;
-- (5c) select Population from city where Population between 1000000 and 5000000;
-- (5d) select Name, population, (select avg(Population) from city) as AvgPop from city;
-- (5e, f, g) 
/* select c1.Name, c1.Population, (select avg(Population) from city) as AvgPop, t1.MaxCityPop as LargestCityPopulationInCountry from city c1 
inner join (select CountryCode, max(Population) as MaxCityPop from city group by CountryCode) as t1 
on c1.CountryCode = t1.CountryCode; */
-- (5h)
/* select c1.Name, c1.Population, (select avg(Population) from city) as AvgPop, t1.MaxCityPop as LargestCityPopulationInCountry from city c1 
inner join (select CountryCode, max(Population) as MaxCityPop from city group by CountryCode) as t1 
on c1.CountryCode = t1.CountryCode where c1.Population > (select avg(Population) from city); */
-- (5i)
select c1.Name, c1.Population, (select avg(Population) from city) as AverageCityPopulation, t1.MaxCityPop as LargestCityPopulationInCountry from city c1 
inner join (select CountryCode, max(Population) as MaxCityPop from city group by CountryCode) as t1 
on c1.CountryCode = t1.CountryCode where c1.Population > (select avg(Population) from city) and c1.Population
in (select Population from city where Population between 1000000 and 5000000);