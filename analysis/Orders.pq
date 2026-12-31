// Excel. Import the original Orders and Returns ranges as Excel tables OrdersRaw and ReturnsRaw.
let
 D=Excel.CurrentWorkbook(){[Name="OrdersRaw"]}[Content],
 R=Excel.CurrentWorkbook(){[Name="ReturnsRaw"]}[Content],
 Keys=Table.Distinct(Table.SelectColumns(R,{"Return Match Key"})),
 Joined=Table.NestedJoin(D,{"Order-Market Key"},Keys,{"Return Match Key"},"Matches",JoinKind.LeftOuter),
 Flag=Table.AddColumn(Joined,"ReturnedFlag",each not Table.IsEmpty([Matches]),type logical),
 Net=Table.AddColumn(Flag,"KeptSales",each if [ReturnedFlag] then 0 else [Sales],type number),
 Result=Table.AddColumn(Net,"KeptProfit",each if [ReturnedFlag] then 0 else [Profit],type number)
in Table.RemoveColumns(Result,{"Matches"})
