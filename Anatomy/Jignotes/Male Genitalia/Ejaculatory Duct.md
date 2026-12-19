---
status: pending
tags: []
subject: Anatomy
topic: Male Genitalia
up: 729
---

# Ejaculatory Duct

The ejaculatory ducts are paired, delicate tubular structures in the male reproductive system responsible for transporting spermatozoa and seminal fluid into the urethra during ejaculation.

#### Formation and Course
1. **Formation:** Each ejaculatory duct is formed by the union of the duct of the seminal vesicle and the narrow terminal portion of the ampulla of the ductus deferens.
2. **Length:** It is approximately **2 cm** (about 0.75 inches) long.
3. **Course:** 
   * The ducts commence at the base of the [[prostate gland]].
   * They run *anteroinferiorly* (downwards and forwards) traversing through the posterior region of the prostate.
   * As they pass through the prostate, the two ducts converge towards the midline.
4. **Termination:** They open into the posterior wall of the prostatic urethra via slit-like orifices. These openings are located on the seminal colliculus (verumontanum), flanking either side of the opening of the prostatic utricle.

> [!warning] Diagram Alert
> sagittal section of the male pelvis showing the formation of the ejaculatory duct and its course through the prostate gland

#### Microanatomy (Histology)
The histological structure of the ejaculatory duct is adapted for the rapid transit of semen, rather than storage or powerful peristalsis:
* **Epithelium:** Lined by a simple columnar or *pseudostratified columnar epithelium* with secretory characteristics. 
* **Mucosa:** Thrown into numerous fine folds, giving the lumen an irregular shape.
* **Muscular Coat:** Unlike the ductus deferens, which has a remarkably thick muscularis layer, the ejaculatory duct possesses **only a thin layer of smooth muscle**. As it penetrates the prostate, its intrinsic smooth muscle gradually blends with the fibromuscular stroma of the prostate gland.

#### Embryology
The ejaculatory duct is entirely mesodermal in origin. It develops from the terminal portion of the embryonic mesonephric duct (Wolffian duct), distal to the budding of the seminal vesicle. 

#### Differences Between Ductus Deferens and Ejaculatory Duct

| Feature | Ductus Deferens (Vas Deferens) | Ejaculatory Duct |
| :--- | :--- | :--- |
| **Origin** | Epididymis (Tail) | Union of Ampulla of Vas & Seminal Vesicle Duct |
| **Termination** | Joins duct of seminal vesicle | Opens into the prostatic urethra |
| **Wall Thickness** | Very thick, cord-like | Thin, delicate |
| **Muscular Layer** | Abundant (Inner longitudinal, Middle circular, Outer longitudinal) | Sparse, blends with prostatic stroma |
| **Function** | Transport of spermatozoa from epididymis | Transport of mixed semen (sperm + seminal fluid) |

#### Clinical Anatomy
* **Ejaculatory Duct Obstruction (EDO):** This condition can be congenital (e.g., Müllerian/utricular cysts compressing the duct) or acquired (e.g., secondary to infections like chlamydia or gonorrhea, or post-surgical scarring). Complete bilateral obstruction leads to *azoospermia* (absence of sperm in the ejaculate) and male infertility, despite normal spermatogenesis in the testes.
* **Retrograde Ejaculation:** Surgical procedures such as Transurethral Resection of the Prostate (TURP) can damage the surrounding sphincters or the ducts themselves, causing semen to be redirected backward into the urinary bladder during orgasm instead of exiting through the external urethral orifice. 

#### Mnemonic
To easily remember the formation of the ejaculatory duct, use the mnemonic **SAVE**:
* **S**eminal vesicle duct
* **A**mpulla of **V**as
* *=* **E**jaculatory duct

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
