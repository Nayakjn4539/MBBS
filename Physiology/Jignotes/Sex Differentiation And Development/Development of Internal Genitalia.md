---
status: pending
tags: []
subject: Physiology
topic: Sex Differentiation And Development
up: 986
---

# Development of Internal Genitalia

The development of the internal genitalia is a highly coordinated process that depends on the genetic sex of the embryo, which dictates gonadal differentiation. The internal genitalia arise from a bipotential stage where two sets of primitive duct systems coexist.

#### The Indifferent Stage (Bipotential Primordia)
During the early stages of embryonic development (up to the 6th–7th week of intrauterine life), the embryo possesses uncommitted gonads and two pairs of primitive genital ducts:
*   **Wolffian duct**: Also known as the mesonephric duct, which is the precursor to the male internal genitalia.
*   **Mullerian duct**: Also known as the paramesonephric duct, which is the precursor to the female internal genitalia.

Development into either male or female internal genitalia ==starts in the 7th week== and depends entirely on the presence or absence of a functioning testis and its hormonal secretions. #pgobg 

> [!warning] Diagram Alert
> Embryonic differentiation of male and female internal genitalia from wolffian and mullerian primordia

---

#### Development of Male Internal Genitalia
Male differentiation is actively driven by genetic and hormonal signals. It requires the presence of a Y chromosome, which contains the [[SRY gene]] (Sex-determining Region of the Y chromosome). 

1. **Gonadal Differentiation**: The SRY gene produces a DNA-binding regulatory protein that acts as a transcription factor, directing the indifferent gonads to differentiate into testes.
2. **Hormonal Secretion**: The newly formed testes contain two crucial endocrine cell types that dictate internal duct development:
   *   **[[Sertoli cells]]**: Secrete **Mullerian-inhibiting substance (MIS)** (also known as Anti-Mullerian hormone). MIS acts to cause the active regression and involution of the Mullerian duct.
   *   **[[Leydig cells]]**: Secrete **[[testosterone]]**. Under the influence of this androgenic hormone, the Wolffian duct is stimulated to survive and differentiate.
3. **Ductal Derivatives**: Stimulated by testosterone, the Wolffian duct differentiates into the mature male internal genitalia.

*Mnemonic to remember Wolffian duct derivatives in males:* **SEED**
*   **S** – [[Seminal vesicles]]
*   **E** – Epididymis
*   **E** – Ejaculatory duct
*   **D** – Ductus deferens (Vas deferens)

*(Note: The [[prostate gland]] and [[bulbourethral glands]] develop as outgrowths of the urogenital sinus, driven by [[dihydrotestosterone]]).*

---

#### Development of Female Internal Genitalia
Female internal genital development is often considered the "default pathway," as it occurs in the absence of male-specific genetic and hormonal signals. It occurs in individuals with a normal **46, XX karyotype**.

1. **Gonadal Differentiation**: In the absence of the Y chromosome and the SRY gene, the indifferent gonads differentiate into [[ovaries]].
2. **Absence of Hormonal Signals**: 
   *   Because there are no Sertoli cells, there is **no Mullerian-inhibiting substance**. The absence of MIS allows the Mullerian duct to naturally persist and develop.
   *   Because there are no Leydig cells, there is **no testosterone**. Without androgenic stimulation, the ==Wolffian duct naturally regresses and disappears (leaving only vestigial remnants such as the epoophoron and Gartner duct).== #pgobg 
1. **Ductal Derivatives**: The uninhibited Mullerian duct proliferates and fuses in the midline to form the mature female internal genitalia:
   *   [[Fallopian tubes]] (Uterine tubes / Oviducts)
   *   [[Uterus]]
   *   Cervix
   *   Upper one-third of the [[Vagina]]

---

#### Summary of Embryonic Duct Derivatives

| Embryonic Structure | Male Derivative (Under Testosterone/MIS) | Female Derivative (Absence of Testosterone/MIS) |
| :--- | :--- | :--- |
| **Wolffian duct (Mesonephric duct)** | Epididymis, Vas deferens, Seminal vesicles, Ejaculatory duct | Regresses (remnants: Gartner duct, epoophoron) |
| **Mullerian duct (Paramesonephric duct)** | Regresses (remnant: appendix testis) | Fallopian tubes, Uterus, Cervix, Upper Vagina |

---

#### Applied Physiology and Clinical Anomalies

Defects in the genetic, gonadal, or hormonal pathways lead to specific abnormalities of sex differentiation.

*   **[[Testicular Feminization Syndrome]] / [[Androgen Insensitivity Syndrome]]**: 
    *   **Genotype:** 46, XY (Genetic male).
    *   **Pathophysiology:** A genetic mutation makes the tissues completely insensitive to [[androgens]]. The testes develop normally (due to the SRY gene) and secrete both testosterone and Mullerian-inhibiting substance. 
    *   **Internal Genitalia Effect:** The Mullerian-inhibiting substance successfully regresses the Mullerian duct (so the patient has no uterus or fallopian tubes). However, because the Wolffian duct cannot respond to testosterone, it also regresses. 
    *   **Result:** The individual has no functional internal genitalia of either sex (blind vaginal pouch) and presents with female external genitalia.
*   **[[Turner Syndrome]]**: 
    *   **Genotype:** 45, XO.
    *   **Pathophysiology:** Gonads fail to develop properly, resulting in non-functional "streak gonads".
    *   **Internal Genitalia Effect:** Because there is no Mullerian-inhibiting substance and no testosterone (due to absent testes), the default female pathway occurs. Female internal genitalia (uterus, fallopian tubes) develop normally, but the individual lacks functional ovaries and cannot undergo spontaneous puberty.
*   **5-alpha-reductase deficiency**:
    *   **Pathophysiology:** Inability to convert testosterone to dihydrotestosterone (DHT).
    *   **Internal Genitalia Effect:** Because testosterone and MIS are completely normal, the **internal male genitalia develop perfectly normally** (they depend on testosterone, not DHT). However, external genitalia (which depend on DHT) are ambiguous or female-like at birth, often virilizing later at puberty due to massive testosterone surges.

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
