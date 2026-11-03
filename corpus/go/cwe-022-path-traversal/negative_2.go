package negative_2

import (
	"archive/zip"
	"errors"
	"io"
	"os"
	"path/filepath"
	"strings"
)

func ExtractVerifiedZip(zipPath, destDir string) error {
	root, err := filepath.Abs(destDir)
	if err != nil {
		return err
	}
	r, err := zip.OpenReader(zipPath)
	if err != nil {
		return err
	}
	defer r.Close()
	for _, f := range r.File {
		target := filepath.Join(root, filepath.Clean(f.Name))
		if !strings.HasPrefix(target, root+string(os.PathSeparator)) {
			return errors.New("zip slip attempt blocked")
		}
		if f.FileInfo().IsDir() {
			continue
		}
		rc, err := f.Open()
		if err != nil {
			return err
		}
		out, err := os.OpenFile(target, os.O_WRONLY|os.O_CREATE|os.O_TRUNC, 0600)
		if err != nil {
			rc.Close()
			return err
		}
		_, _ = io.CopyN(out, rc, 1<<20)
		out.Close()
		rc.Close()
	}
	return nil
}
