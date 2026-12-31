// Set FolderPath to a text parameter containing the source directory.
let
 Files=Table.SelectRows(Folder.Contents(FolderPath),each List.Contains({"yellow_tripdata_2020-05.csv","yellow_tripdata_2020-06.csv"},[Name])),
 Raw=if Table.RowCount(Files)<>2 then error "Two monthly files required" else Table.Combine(List.Transform(Files[Content],each Table.PromoteHeaders(Csv.Document(_, [Delimiter=",", Encoding=65001])))),
 Typed=Table.TransformColumnTypes(Raw,{{"tpep_pickup_datetime",type datetime},{"tpep_dropoff_datetime",type datetime},{"trip_distance",type number},{"total_amount",type number},{"PULocationID",Int64.Type}},"en-US"),
 Scope=Table.SelectRows(Typed, each [tpep_pickup_datetime]>=#datetime(2020,5,1,0,0,0) and [tpep_pickup_datetime]<#datetime(2020,7,1,0,0,0)),
 Hours=Table.AddColumn(Scope,"Hour",each Time.Hour(DateTime.Time([tpep_pickup_datetime])),Int64.Type),
 Dur=Table.AddColumn(Hours,"Minutes",each Duration.TotalMinutes([tpep_dropoff_datetime]-[tpep_pickup_datetime]),type number),
 Trips=Table.AddColumn(Dur,"Valid",each [Minutes]>0 and [Minutes]<=180 and [trip_distance]>=0.01 and [trip_distance]<=100 and [total_amount]>=0.01 and [total_amount]<=1000,type logical)
in Trips
