package main

import (
	"embed"
	"fmt"
	"io/fs"
	"net"
	"net/http"
	"os/exec"
	"runtime"
	"time"
)

//go:embed index.html screens.json assets
var files embed.FS

func main() {
	sub, _ := fs.Sub(files, ".")
	ln, err := net.Listen("tcp", "127.0.0.1:8765")
	if err != nil {
		ln, err = net.Listen("tcp", "127.0.0.1:0")
		if err != nil {
			panic(err)
		}
	}
	url := "http://" + ln.Addr().String() + "/"
	fmt.Println("ULTRON Ultimate is running at", url)
	fmt.Println("338 screens. Keep this window open. Close it to stop ULTRON.")
	go func() {
		time.Sleep(400 * time.Millisecond)
		switch runtime.GOOS {
		case "windows":
			exec.Command("rundll32", "url.dll,FileProtocolHandler", url).Start()
		case "darwin":
			exec.Command("open", url).Start()
		default:
			exec.Command("xdg-open", url).Start()
		}
	}()
	http.Serve(ln, http.FileServer(http.FS(sub)))
}
