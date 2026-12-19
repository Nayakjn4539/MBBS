---
status: pending
tags: []
subject: Pharmacology
topic: Androgens And Related Drugs
up: 284
---

# Synthetic Androgens

### Synthetic Androgens and Anabolic Steroids

Synthetic androgens are chemically modified derivatives of [[testosterone]]. The primary pharmacological goals of synthesizing these compounds are to prolong the duration of action, improve oral bioavailability (by bypassing extensive hepatic first-pass metabolism), and separate the anabolic effects (tissue building) from the androgenic effects (masculinizing/virilizing effects). 

> [!warning] Diagram Alert
> chemical structure modifications of testosterone highlighting the 17-alpha-alkylation for oral bioavailability

### Mechanism of Action
* **Receptor Binding:** Like endogenous hormones, synthetic androgens and [[anabolic steroids]] passively diffuse into target cells and bind to specific intracellular androgen receptors.
* **Active Metabolites:** In certain target tissues (e.g., [[prostate gland]], [[seminal vesicles]], epididymis, and skin), the androgen must be converted into the more active ligand, [[dihydrotestosterone]] (DHT), by the enzyme 5α-reductase.
* **Gene Expression:** The receptor-hormone complex migrates to the nucleus, where it acts as a transcription factor, altering gene transcription to promote protein synthesis, muscle growth, and the development of male sex characteristics.

### Classification of Synthetic Androgens

| Route of Administration | Important Drug Examples | Key Pharmacological Features |
| :--- | :--- | :--- |
| **Oral Preparations (17α-alkylated)** | Methyltestosterone, Fluoxymesterone, [[Danazol]], Stanozolol, Oxymetholone | Possess a 17α-alkyl substitution that retards hepatic degradation, making them orally effective. However, this structural change significantly increases the risk of [[Alcohol Toxicity\|hepatotoxicity]]. |
| **Parenteral Preparations (Esterified)** | Nandrolone decanoate, Nandrolone phenylpropionate | Administered via deep intramuscular injection. Highly lipid-soluble; slowly released from the injection site, providing a longer duration of action. |

### Therapeutic Uses
Despite their potential for toxicity, synthetic androgens and anabolic steroids have distinct clinical applications:
* **Hypogonadism:** Used for androgen replacement in males with primary hypogonadism (e.g., testicular dysfunction) or secondary hypogonadism (due to hypothalamus failure or pituitary gland failure). *Note: Not approved for normal age-related declining testosterone.*
* **Catabolic States and Chronic Wasting:** Used to promote weight gain and prevent nitrogen loss in chronic wasting syndromes associated with [[human immunodeficiency virus]] ([[HIV  AIDS|HIV]]) infection, severe trauma, or cancer.
* **[[Endometriosis]] and Fibrocystic Breast Disease:** Danazol (a weak androgen with antiestrogenic activity) suppresses the pituitary-ovarian axis and is utilized in these gynecological conditions.
* **Menopausal Symptoms:** Specific formulations of methyltestosterone are sometimes combined with [[estrogen]] for women experiencing severe menopausal symptoms unresponsive to estrogen alone.
* **[[Osteoporosis]]:** May be used in elderly males or for bone mineral loss due to prolonged immobilization, though [[bisphosphonates]] remain the preferred first-line therapy.
* **Refractory Anemias:** Historically used to stimulate [[erythropoiesis]] in hypoplastic anemia and hemolytic anemia, though recombinant erythropoietin has largely replaced them in modern practice.

### Misuse and Abuse
Anabolic steroids are frequently abused by athletes and bodybuilders to illegally increase lean body mass, muscle strength, and endurance. Due to the high potential for abuse and severe health risks, they are strictly regulated as controlled substances. Some compounds, like [[dehydroepiandrosterone]] (DHEA), have been touted as "performance enhancers" or "antiaging hormones," but evidence supporting these claims at normal therapeutic doses is lacking.

### Adverse Effects
The adverse effect profile of synthetic androgens is extensive and affects multiple organ systems:

**Mnemonic: "MAD LIVER"**
* **M**asculinization (Virilization in females)
* **A**cne and [[Alopecia Areata|Alopecia]]
* **D**ecreased [[spermatogenesis]] (Males)
* **L**ipid profile worsening
* **I**ncreased libido
* **V**oice deepening
* **E**dema and Weight gain
* **R**etarded bone growth (Children)

| Patient Population | Major Adverse Effects |
| :--- | :--- |
| **Females** | Virilization (deepening of voice, [[hirsutism]], male-pattern baldness, clitoral enlargement), acne, weight gain, decreased breast size, and menstrual irregularities. |
| **Males** | [[Testicular atrophy]], decreased spermatogenesis and infertility (due to negative feedback inhibition of [[gonadotropins]]), [[gynecomastia]] (due to aromatization of exogenous androgens to estrogens), and [[priapism]]. |
| **Children** | Premature closure of the epiphyseal plates, leading to stunted ultimate stature (shortness). |
| **General / Systemic** | **Hepatic:** Hepatotoxicity, cholestatic jaundice, and increased risk of hepatic carcinoma (specifically with 17α-alkylated compounds like oxymetholone and stanozolol). <br><br> **Cardiovascular:** Worsening of the [[Lipid Metabolism And Transport\|lipid profile]] (decreased [[High Density Lipoprotein\|high-density lipoprotein]], increased [[Low-Density Lipoproteins\|low-density lipoprotein]]), fluid retention leading to [[Systemic hypertension\|hypertension]] and [[edema]]. |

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
