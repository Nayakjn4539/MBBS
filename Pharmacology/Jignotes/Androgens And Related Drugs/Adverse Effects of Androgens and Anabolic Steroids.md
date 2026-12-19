---
status: pending
tags: []
subject: Pharmacology
topic: Androgens And Related Drugs
up: 287
---

# Adverse Effects of Androgens and Anabolic Steroids

The adverse effects of androgens and anabolic steroids span across multiple organ systems and manifest differently depending on the age and sex of the patient. While anabolic steroids were developed to minimize virilizing effects, they carry an identical adverse effect profile, especially when used in high or illicit doses (e.g., by athletes for performance enhancement).

#### 1. Effects in Adult Males

- **Reproductive & Endocrine:**
  - **Oligozoospermia and [[Testicular atrophy]]:** Exogenous [[testosterone]] administration causes feedback inhibition of pituitary [[gonadotropins]] (LH and FSH), suppressing endogenous testosterone production and spermatogenesis.
  - **[[Gynecomastia]]:** Occurs due to the peripheral conversion of excess testosterone to [[estrogens]] via the aromatase enzyme.
  - **[[Priapism]]:** Frequent, sustained, and often painful erections may occur, particularly at the beginning of therapy.
- **Genitourinary:** Exacerbation of [[benign prostatic hyperplasia]] (BPH) or stimulation of prostate cancer growth.

#### 2. Effects in Adult Females

- **Virilization (Masculinization):**
  - Development of [[hirsutism]] (excess body and facial hair).
  - Deepening of voice (often irreversible even after discontinuation of therapy).
  - Enlargement of the clitoris (clitoromegaly).
  - Decreased breast size and male-pattern [[Alopecia Areata|alopecia]].
- **Gynecological:** Menstrual irregularities and [[amenorrhea]].
- **Pregnancy:** Strictly contraindicated due to the risk of severe teratogenicity, specifically the masculinization of the female [[Human Chorionic Gonadotropin|fetus]].

#### 3. Effects in Children

- **Males:** [[Precocious puberty]] and premature onset of sexual behavior.
- **Both Sexes:** **Premature epiphyseal closure**, leading to the stunting of linear bone growth and a shortened ultimate adult stature.

#### 4. General and Systemic Effects (All Demographics)

- **Hepatic Toxicity:**
  - Primarily associated with 17α-alkylated compounds (e.g., methyltestosterone, oxymetholone, stanozolol).
  - Can cause dose-dependent cholestatic jaundice and cholestatic hepatitis (usually reversible upon discontinuation).
  - Prolonged oral use increases the incidence of benign liver tumors and rare hepatic carcinoma.
- **Cardiovascular and Metabolic:**
  - **Lipid Profile Alterations:** Significant lowering of [[High Density Lipoprotein|high-density lipoprotein]] (HDL) and rise in [[Low-Density Lipoproteins|low-density lipoprotein]] (LDL), heavily accelerating the risk of [[atherosclerosis]] and coronary artery disease.
  - **Fluid Balance:** Sodium retention and [[edema]], which can exacerbate underlying [[heart failure]] or renal disease.
- **Dermatological:** Severe [[acne vulgaris]] due to increased sebaceous gland activity.
- **Psychiatric/CNS:** Increased libido, mood swings, aggressive behavior, and extreme irritability (often termed "roid rage" in the context of anabolic steroid abuse).

> [!warning] Diagram Alert
> Flowchart demonstrating the negative feedback loop of exogenous androgens on the hypothalamus and anterior pituitary, leading to reduced LH/FSH and subsequent testicular atrophy and oligozoospermia.

### Summary Table of Adverse Effects

| System / Category         | Key Adverse Effects                                                                      |
| :------------------------ | :--------------------------------------------------------------------------------------- |
| **Hepatic**               | Cholestatic jaundice, Hepatic carcinoma, Hepatotoxicity                          |
| **Cardiovascular**        | Edema, Decreased high-density lipoprotein, Increased low-density lipoprotein |
| **Reproductive (Male)**   | Testicular atrophy, Oligozoospermia, Gynecomastia, Priapism              |
| **Reproductive (Female)** | Virilization, Hirsutism, Deepening of voice, Menstrual irregularities    |
| **Pediatric**             | Premature epiphyseal closure, Precocious puberty                                 |
| **Dermatological**        | Acne vulgaris, Male-pattern alopecia                                             |

### Easy-to-Remember Mnemonic

To remember the high-yield side effects of Androgens and Anabolic Steroids, think of the phrase **"MALE TOXIC"**:

- **M** - **M**asculinization (Virilization in females)
- **A** - **A**cne and **A**lopecia
- **L** - **L**ipid profile changes (↓ HDL, ↑ LDL)
- **E** - **E**dema (Sodium retention)
- **T** - **T**esticular atrophy
- **O** - **O**ligozoospermia
- **X** - **X**-tra liver issues (Cholestatic jaundice, Hepatic carcinoma)
- **I** - **I**rregular menses / Increased libido
- **C** - **C**losure of epiphyses prematurely (Stunting of stature)

---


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
