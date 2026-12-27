package store
import (
 "context"
 "database/sql"
)
type Item struct { ID int64; Quantity int64 }
type Queries struct { db *sql.DB }
func New(db *sql.DB) *Queries { return &Queries{db:db} }
func (q *Queries) ListItems(ctx context.Context) ([]Item,error) {
 rows, err := q.db.QueryContext(ctx, "SELECT id, quantity FROM items ORDER BY id")
 if err != nil { return nil,err }; defer rows.Close()
 var items []Item
 for rows.Next() { var i Item; if err:=rows.Scan(&i.ID,&i.Quantity);err!=nil{return nil,err};items=append(items,i) }
 return items,rows.Err()
}
