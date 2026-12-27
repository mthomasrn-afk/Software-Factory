package store
import (
 "context"
 "database/sql"
 "database/sql/driver"
 "errors"
 "io"
 "strings"
 "testing"
)
type drv struct{}
func(drv) Open(string)(driver.Conn,error){return conn{},nil}
type conn struct{}
func(conn) Prepare(string)(driver.Stmt,error){return nil,errors.New("unexpected prepare")}
func(conn) Close()error{return nil}
func(conn) Begin()(driver.Tx,error){return nil,errors.New("unexpected transaction")}
func(conn) QueryContext(_ context.Context,q string,_ []driver.NamedValue)(driver.Rows,error){
 if !strings.Contains(q,"SELECT id, quantity FROM items ORDER BY id"){return nil,errors.New("unexpected query")}
 return &rows{},nil
}
type rows struct{n int}
func(*rows) Columns()[]string{return []string{"id","quantity"}}
func(*rows) Close()error{return nil}
func(r *rows) Next(out []driver.Value)error{
 switch r.n {case 0: out[0],out[1]=int64(1),int64(9);case 1:out[0],out[1]=int64(2),int64(4);default:return io.EOF}
 r.n++;return nil
}
func TestListItems(t *testing.T){
 sql.Register("dsg-a12-synthetic",drv{})
 db,e:=sql.Open("dsg-a12-synthetic",""); if e!=nil{t.Fatal(e)};defer db.Close()
 got,e:=New(db).ListItems(context.Background()); if e!=nil{t.Fatal(e)}
 if len(got)!=2||got[0].ID!=1||got[0].Quantity!=9||got[1].ID!=2||got[1].Quantity!=4{t.Fatalf("wrong result: %+v",got)}
}
