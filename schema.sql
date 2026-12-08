CREATE TABLE IF NOT EXISTS cars(id INTEGER PRIMARY KEY, make TEXT NOT NULL, model TEXT NOT NULL, year INTEGER NOT NULL, price INTEGER NOT NULL, mileage INTEGER NOT NULL, body TEXT, color TEXT, drivetrain TEXT, seller TEXT, location TEXT, description TEXT);
CREATE INDEX IF NOT EXISTS idx_cars_make_model ON cars(make,model);
CREATE INDEX IF NOT EXISTS idx_cars_price ON cars(price);
CREATE TABLE IF NOT EXISTS inquiries(id INTEGER PRIMARY KEY, car_id INTEGER NOT NULL REFERENCES cars(id), name TEXT NOT NULL, email TEXT NOT NULL, message TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
INSERT OR IGNORE INTO cars VALUES
(1,'BMW','330i',2021,25995,38500,'Sedan','White','AWD','Metro Auto','Staten Island, NY','Sport sedan with a comfortable interior and automatic transmission.'),
(2,'Toyota','Camry SE',2022,22900,31000,'Sedan','Silver','FWD','Harbor Motors','Brooklyn, NY','Practical daily driver with excellent space.'),
(3,'Honda','Civic Sport',2023,24500,22000,'Sedan','Blue','FWD','City Auto','Queens, NY','Compact sedan with sporty design.'),
(4,'Ford','Mustang GT',2020,31900,42000,'Coupe','Red','RWD','Metro Auto','Staten Island, NY','Performance coupe with a V8.'),
(5,'Hyundai','Tucson SEL',2022,21800,36000,'SUV','Gray','AWD','Harbor Motors','Brooklyn, NY','Versatile crossover with room for cargo.'),
(6,'Mercedes-Benz','C300',2021,28900,33500,'Sedan','Black','AWD','City Auto','Queens, NY','Luxury sedan with refined styling.'),
(7,'Toyota','RAV4 XLE',2020,23900,51000,'SUV','Green','AWD','Metro Auto','Staten Island, NY','Spacious crossover for everyday trips.'),
(8,'Honda','Accord LX',2019,17900,64500,'Sedan','Silver','FWD','City Auto','Queens, NY','Roomy midsize sedan at an accessible price.');
