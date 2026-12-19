---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 259
---

# Development of Genital Ducts in Males

### The Indifferent Stage of Genital Ducts
During the early embryonic period (up to the 7th week of intrauterine life), the developing embryo is in an ambisexual or indifferent stage. Both male and female embryos possess two pairs of genital ducts:
*   **Mesonephric ducts** (Wolffian ducts): The precursors to the male reproductive tract.
*   **Paramesonephric ducts** (Müllerian ducts): The precursors to the female reproductive tract.

> [!warning] Diagram Alert
> visual representation of the indifferent stage of the genital tract showing both mesonephric and paramesonephric ducts alongside the developing gonad

### Genetic and Hormonal Control of Male Duct Development
The differentiation of the indifferent duct system into the male genital tract is actively driven by hormonal signals from the developing fetal testis. Without these specific signals, the female pathway is the "default" development program.

1.  **[[SRY gene]]**: Located on the Y chromosome, this gene codes for the testis-determining factor, causing the indifferent gonad to differentiate into a testis.
2.  **Müllerian inhibiting substance (MIS) / Anti-Müllerian Hormone (AMH)**: Produced by the [[Sertoli cells]] of the fetal testis. This hormone causes the active regression and involution of the paramesonephric ducts.
3.  **[[Testosterone]]**: Produced by the [[Leydig cells]] (interstitial cells) of the fetal testis. Testosterone stimulates the survival and differentiation of the mesonephric ducts into the definitive male genital ducts.

### Derivatives of the Mesonephric (Wolffian) Ducts
Under the influence of testosterone, the mesonephric duct elongates, becomes highly coiled in some regions, and gives rise to the primary male genital ducts. 

The main derivatives include:
*   **[[Epididymis]]**: The highly coiled cranial part of the mesonephric duct forms the canal of the epididymis.
*   **Ductus deferens (Vas deferens)**: The distal portion of the mesonephric duct thickens and forms the ductus deferens.
*   **[[Seminal vesicle]]**: Arises as a lateral outgrowth or diverticulum from the lower (caudal) end of the mesonephric duct.
*   **[[Ejaculatory duct]]**: Formed by the portion of the mesonephric duct lying between the origin of the seminal vesicle and its opening into the prostatic urethra.
*   **Trigone of urinary bladder**: Formed by the absorption of the caudal ends of the mesonephric ducts into the posterior wall of the primitive urogenital sinus.
*   **Posterior wall of the prostatic urethra**: The segment cranial to the opening of the ejaculatory ducts is derived from the absorbed mesonephric ducts.

> ***Mnemonic for Mesonephric Duct Derivatives in Males:*** 
> Remember the word **SEED**
> *   **S**eminal vesicles
> *   **E**pididymis
> *   **E**jaculatory duct
> *   **D**uctus deferens

### Fate of the Mesonephric Tubules
Most of the mesonephric tubules degenerate, but a few persist and associate with the male reproductive system.
*   **Functional Remnants**: The 5 to 12 most cranial persisting mesonephric tubules establish contact with the rete testis and form the **vasa efferentia** (efferent ductules).
*   **Vestigial Remnants**:
    *   *Superior aberrant ductules* (epigenital tubules): Connected to the testis but not the epididymis.
    *   *Inferior aberrant ductules*: Connected to the epididymis but not the testis.
    *   *Paradidymis* (Organ of Giraldes): Free blind tubules lying in the spermatic cord above the head of the epididymis, connected to neither structure.

### Vestigial Remnants of the Paramesonephric (Müllerian) Ducts in Males
Due to the secretion of Müllerian inhibiting substance, the paramesonephric ducts largely disappear in males. However, small vestigial remnants persist:
1.  **Appendix of testis** (Hydatid of Morgagni): A small pedunculated body attached to the upper pole of the testis, representing the cranial end of the paramesonephric duct.
2.  **Prostatic utricle**: Derived from the fused caudal ends of the paramesonephric ducts that connect to the urogenital sinus. It is considered the male homologue of the female vagina and uterus.

### Development of Accessory Male Genital Glands

#### 1. [[Prostate Gland]]
The prostate gland develops during the 11th–12th postmenstrual weeks from multiple endodermal outgrowths (buds) arising from the lining of the prostatic urethra. 
*   **Inner glandular zone**: Arises from buds of the mesodermal part of the prostatic urethra (absorbed mesonephric ducts).
*   **Outer glandular zone**: Arises from endodermal buds of the urogenital sinus. This zone is frequently the site of prostatic carcinoma later in life.
*   **Stroma and Capsule**: Developed from the surrounding condensed [[mesenchyme]].

#### 2. [[Bulbourethral Glands]] (Cowper's Glands)
These glands develop as bilateral outgrowths from the endodermal lining of the spongy part of the urogenital sinus.

> [!warning] Diagram Alert
> flowchart showing the embryological origins of the male genital ducts and accessory glands from the mesonephric duct, paramesonephric duct, and urogenital sinus

### Summary of Embryonic Structures and Their Male Derivatives

| Embryonic Primordium | Definitive Male Derivative |
| :--- | :--- |
| **Mesonephric duct** | Epididymis, Ductus deferens, Seminal vesicle, Ejaculatory duct, Appendix of epididymis |
| **Mesonephric tubules** | Vasa efferentia (efferent ductules), Paradidymis |
| **Paramesonephric duct** | Appendix of testis, Prostatic utricle |
| **Urogenital sinus** | Prostate gland, Bulbourethral glands, [[Urinary bladder]], [[Urethra]] (except navicular fossa) |
| **Müllerian tubercle** | Seminal colliculus (Verumontanum) |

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
