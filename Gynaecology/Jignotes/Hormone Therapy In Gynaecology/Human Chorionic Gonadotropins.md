---
status: pending
tags: []
subject: Gynaecology
topic: Hormone Therapy In Gynaecology
up: 127
---

# Human Chorionic Gonadotropins

### Human Chorionic Gonadotropins (hCG)

**Definition and Structure**
[[Human Chorionic Gonadotropin]] (hCG) is a glycoprotein hormone. Endogenously, it is produced by the syncytiotrophoblast of the placenta during pregnancy to maintain the corpus luteum. In gynecological therapy, it is used as a potent pharmacological agent.

*   **Structure**: It is a heterodimer composed of two non-covalently linked subunits:
    *   **Alpha ($\alpha$) subunit**: Identical to the alpha subunits of [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (LH), Follicle Stimulating Hormone (FSH), and Thyroid Stimulating Hormone (TSH).
    *   **Beta ($\beta$) subunit**: Structurally distinct; confers biological specificity. It shares significant structural homology with the beta subunit of Luteinizing Hormone.
*   **Half-life**: Exogenous hCG has a long biological half-life (approximately 24 hours), which is significantly longer than endogenous LH.

**Mechanism of Action**
*   **Receptor Binding**: Due to its structural similarity to LH, hCG binds to the **LH/CG receptors** on the [[granulosa cells]] and [[theca cells]] of the ovary.
*   **LH Surge Mimicry**: In therapeutic protocols, hCG administration substitutes for the endogenous Luteinizing Hormone surge.
*   **Final Maturation**: It induces the resumption of meiosis in the oocyte (final follicular maturation) and subsequent follicular rupture (ovulation).
*   **Luteotropic Effect**: It maintains the structural integrity of the [[corpus luteum]] and stimulates it to secrete [[progesterone]] and [[Cholesterol to steroid hormones|estradiol]].

> [!warning] Diagram Alert
> mechanism of action showing hCG binding to LH receptors on the dominant follicle causing oocyte maturation and rupture

**Preparations and Dosage**

| Preparation Type | Source | Route of Administration | Common Dosage |
| :--- | :--- | :--- | :--- |
| **Urinary hCG** | Extracted from the urine of pregnant women | Intramuscular (IM) | 5,000 to 10,000 IU |
| **Recombinant hCG** (r-hCG) | Genetic engineering (Chinese Hamster Ovary cells) | Subcutaneous (SC) | 250 mcg (equivalent to approx. 6500 IU urinary hCG) |

**Indications in Gynecology**

1.  **Induction of Ovulation (The "Trigger Shot")**
    *   This is the primary use in Infertility management.
    *   Used in cycles stimulated with Clomiphene Citrate, Letrozole, or [[Gonadotropins]] (hMG/FSH).
    *   **Criteria for Administration**: Administered when the dominant follicle reaches a pre-ovulatory size (typically **18–20 mm**) on transvaginal ultrasound.
    *   **Timing**: [[Ovulation]] generally occurs **34–36 hours** after the hCG injection. This timing allows for:
        *   Timed Intercourse.
        *   Intrauterine Insemination (IUI).
        *   Oocyte retrieval in [[Assisted Reproductive Technology]] (ART/IVF).

2.  **Luteal Phase Support**
    *   hCG can be administered in the luteal phase to stimulate the corpus luteum to produce endogenous progesterone, thereby supporting the endometrium for implantation.

3.  **Male Infertility (Hypogonadotropic Hypogonadism)**
    *   Though a gynecological note, it is relevant to know that hCG stimulates the [[Leydig cells]] in the testes to secrete [[testosterone]] and is used to induce spermatogenesis.

**Side Effects and Complications**

*   **[[Ovarian Hyperstimulation Syndrome]] (OHSS)**: This is the most serious complication. hCG is the specific "trigger" that initiates the vascular permeability cascade leading to OHSS. If a patient is at high risk for OHSS (many follicles, high estradiol), the hCG trigger may be withheld or replaced (e.g., with a GnRH agonist).
*   **Multiple Pregnancy**: Due to the simultaneous rupture of multiple follicles.
*   **False Positive Pregnancy Test**: Exogenous hCG is cleared slowly by the kidneys. A urinary or serum beta-hCG pregnancy test may remain positive for up to **10 days** after the injection, potentially mimicking an early pregnancy.
*   **Injection Site Reactions**: Pain or redness, particularly with IM preparations.

**Contraindications**
*   Active Ovarian Hyperstimulation Syndrome.
*   Sex hormone-dependent tumors (e.g., [[Ovarian cancer]], [[Breast cancer]]).
*   Uncontrolled thyroid or adrenal dysfunction.

**Mnemonic for hCG Clinical Use**
**"The 3 M's of hCG"**
*   **M**imics LH (Mechanism)
*   **M**atures the egg (Function)
*   **M**aintains Corpus Luteum (Support)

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
