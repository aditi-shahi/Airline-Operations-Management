// Assignment 2: Airline Operations Analysis
// Dataset is a reproducible synthetic teaching dataset, NOT real airline performance.
// Import: mongoimport --db airline_ops_db --collection flights --file data/flights_clean.jsonl
use airline_ops_db;
db.flights.createIndex({flight_id:1},{unique:true});
db.flights.createIndex({carrier_code:1});
db.flights.createIndex({origin:1,destination:1});
db.flights.createIndex({flight_date:1});

// Business Problem 1: Which carriers have the strongest on-time arrival performance?
// Population: operated flights (exclude cancelled/diverted).
// On-time = arrival delay <= 15 minutes; denominator = operated flights.
db.flights.aggregate([
 {$match:{cancelled:0,diverted:0,arrival_delay_min:{$type:'number'}}},
 {$group:{_id:{code:'$carrier_code',name:'$carrier_name'},operated:{$sum:1},on_time:{$sum:{$cond:[{$lte:['$arrival_delay_min',15]},1,0]}},avg_arrival_delay:{$avg:'$arrival_delay_min'}}},
 {$set:{on_time_pct:{$multiply:[{$divide:['$on_time','$operated']},100]}}},
 {$sort:{on_time_pct:-1}}
]);

// Business Problem 2: Which routes have the highest late-arrival rate?
// Threshold: at least 12 scheduled records per route to avoid ranking tiny samples.
// Late = arrival delay > 15 minutes. Denominator = operated flights.
db.flights.aggregate([
 {$group:{_id:{origin:'$origin',destination:'$destination'},scheduled:{$sum:1},cancelled:{$sum:'$cancelled'},diverted:{$sum:'$diverted'},operated:{$sum:{$cond:[{$and:[{$eq:['$cancelled',0]},{$eq:['$diverted',0]}]},1,0]}},late:{$sum:{$cond:[{$and:[{$eq:['$cancelled',0]},{$eq:['$diverted',0]},{$gt:['$arrival_delay_min',15]}]},1,0]}}}},
 {$match:{scheduled:{$gte:12},operated:{$gt:0}}},
 {$set:{late_pct:{$multiply:[{$divide:['$late','$operated']},100]}}},
 {$sort:{late_pct:-1,operated:-1}},{$limit:10}
]);

// Supporting check: reconcile flight totals and cancellations
 db.flights.aggregate([{$group:{_id:null,scheduled:{$sum:1},cancelled:{$sum:'$cancelled'},diverted:{$sum:'$diverted'}}},{$project:{_id:0,scheduled:1,cancelled:1,diverted:1,operated:{$subtract:['$scheduled',{$add:['$cancelled','$diverted']}]}}}]);
