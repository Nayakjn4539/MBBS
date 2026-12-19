---
status: pending
tags: []
subject: Physiology
topic: Sex Differentiation And Development
up: 984
---

# Mullerian Inhibiting Substance

### **Overview of Mullerian Inhibiting Substance (MIS)**
Mullerian Inhibiting Substance (MIS), also commonly known as Mullerian Inhibiting Factor (MIF) or Anti-Mullerian Hormone (AMH), is a critical glycoprotein hormone involved in male [[sex differentiation]] and embryonic development. 

### **Source of Secretion**
* Synthesized and secreted by the [[Sertoli cells]] (nurse cells) of the fetal testes.
* Its production is initiated early in intrauterine life following the differentiation of the testes, which is triggered by the [[SRY gene]] and Testis Determining Factor (TDF) located on the Y chromosome.

### **Physiological Functions**
#### **1. Regression of the Mullerian Ducts**
* In early embryonic development, both male and female fetuses possess a bipotential genital duct system: the Mullerian ducts (paramesonephric ducts) and the Wolffian ducts (mesonephric ducts).
* In male fetuses, the secretion of MIS by the Sertoli cells actively inhibits and causes the regression of the Mullerian ducts.
* This crucial regression prevents the formation of female internal reproductive structures, namely the [[uterus]], [[fallopian tubes]], and the upper portion of the [[vagina]].
* Concurrently, [[testosterone]] secreted by the [[Leydig cells]] of the testes stimulates the Wolffian ducts to differentiate into the male internal genitalia (such as the epididymis and vas deferens).

#### **2. Role in Testicular Descent**
* The descent of the testes from the abdominal cavity to their final position in the scrotum occurs in sequential phases before birth.
* **Transabdominal Phase**: The initial migration of the testes into the inguinal region strongly depends on the action of Mullerian inhibiting substance (MIS).
* **Inguinoscrotal Phase**: The subsequent descent from the inguinal region into the scrotum depends primarily on testosterone and other associated factors.

### **Applied Physiology**
* **[[Cryptorchidism]] (Undescended Testes)**: 
  * Defined as the failure of one or both testes to descend from the abdomen into the scrotum before birth.
  * Because MIS governs the initial transabdominal phase of descent, a deficiency in MIS or its receptors can arrest the testes in the abdominal cavity, directly contributing to cryptorchidism.
* **Persistent Mullerian Duct Syndrome**:
  * A rare form of [[pseudohermaphroditism]] where a genetically male fetus lacks functional MIS or its corresponding receptors.
  * This results in a phenotypically normal male (driven by normal testosterone levels) who inadvertently retains female internal organs (e.g., a rudimentary uterus and fallopian tubes) due to the failure of the Mullerian ducts to regress.

> [!warning] Diagram Alert
> Flowchart illustrating the role of the SRY gene, Testis Determining Factor, Sertoli cells, and Mullerian Inhibiting Substance in male sex differentiation and Mullerian duct regression

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
