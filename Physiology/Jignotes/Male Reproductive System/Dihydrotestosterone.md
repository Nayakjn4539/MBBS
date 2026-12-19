---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1016
---

# Dihydrotestosterone

### Dihydrotestosterone (DHT)

Dihydrotestosterone (DHT) is a highly potent, biologically active androgen derived from [[testosterone]]. It plays a critical role in the sexual differentiation of the male fetus and the development of male secondary sexual characteristics during puberty and adulthood.

#### Synthesis and Source
DHT is not the primary hormone secreted by the testes; rather, it is mostly produced at the site of its target tissues.
*   **Peripheral Conversion (80%):** The vast majority of circulating DHT is formed by the peripheral conversion of testosterone within target tissues (e.g., [[prostate gland]], skin, and hair follicles). 
*   **Testicular Secretion (20%):** A smaller fraction is synthesized directly within the testes by the action of 5α-reductase on testosterone within the [[Leydig cells]].
*   **Enzyme Involved:** The conversion of testosterone to dihydrotestosterone is catalyzed by the intracellular enzyme **5α-reductase**.

**Types of 5α-reductase:**
1.  **Type 1 5α-reductase:** Present in skin throughout the body and is the dominant enzyme in the scalp.
2.  **Type 2 5α-reductase:** Predominantly expressed in genital skin and the prostate gland.

> [!warning] Diagram Alert
> Flowchart illustrating the biosynthetic pathway from Cholesterol to Testosterone in Leydig cells, and its subsequent peripheral conversion to Dihydrotestosterone by the enzyme 5-alpha reductase in target tissues.

#### Mechanism of Action
DHT operates via the classic steroid hormone signaling pathway but with significantly higher potency than its precursor.
1.  **Binding:** After entering the target cell, DHT binds to the intracellular androgen receptor (NR3C4). 
2.  **Potency:** DHT has 2 to 3 times more binding affinity for the androgen receptor than testosterone. The resulting DHT-receptor complex is far more stable than the testosterone-receptor complex. 
3.  **Transcription:** The complex migrates to the cell nucleus, binds to specific DNA sequences, and induces DNA-RNA transcription.
4.  **Translation:** This leads to the synthesis of new cellular proteins that manifest the physiological effects of the hormone. 
*   *Note:* Because of its high affinity and complex stability, DHT effectively amplifies the action of testosterone in specific target tissues.

#### Physiological Functions
The physiological impact of DHT is distinct from that of testosterone and is strictly age- and tissue-dependent.

| Life Stage | Physiological Effects of Dihydrotestosterone |
| :--- | :--- |
| **Fetal Life** | Drives the intrauterine differentiation and development of the **external male genitalia** (formation of the penis, scrotum, and penile urethra).<br>Stimulates the development of the prostate gland. |
| **Puberty & Adulthood** | Promotes the growth of the prostate gland.<br>Induces **male pattern hair growth** (e.g., beard growth, body hair).<br>Stimulates **sebum formation** (often contributing to acne during puberty).<br>Implicated in the development of male pattern baldness (receding hairline) via its action on scalp hair follicles. |

**Mnemonic for DHT Functions:**
**DHT** stands for:
*   **D**evelopment of external genitalia & prostate
*   **H**airy face and body (and loss of scalp hair)
*   **T**hick sebum (acne)

#### Applied Physiology and Clinical Aspects

##### 1. Congenital 5α-Reductase Deficiency
A genetic mutation in the gene coding for **Type 2 5α-reductase** results in a unique form of [[male pseudohermaphroditism]].
*   **At Birth:** The XY fetus develops normal male internal genitalia (which are dependent on testosterone, not DHT) but fails to virilize externally. The infant is typically born with ambiguous or female-like [[external genitalia]] and is often raised as a female.
*   **At Puberty:** A massive surge of testosterone from the testes partially overcomes the missing DHT amplification. The individual experiences virilization: male body contours develop, the voice deepens, and the clitoris enlarges significantly to form a functional penis.
*   **Clinical Name:** Because of the dramatic phenotypic shift at puberty, this condition is classically referred to as **Penis-at-12 syndrome**.

##### 2. [[Benign Prostatic Hyperplasia]] (BPH)
DHT acts as a potent growth factor for the prostate gland. In aging men, continuous stimulation by DHT can lead to the benign, nodular enlargement of the prostate, causing urinary retention and discomfort.
*   **Pharmacological Treatment:** 5α-reductase inhibitors (e.g., **[[5-Alpha Reductase Inhibitors|Finasteride]]**) are used clinically to block the conversion of testosterone to DHT. This selectively shrinks the prostate gland and restores normal urinary flow without drastically affecting overall circulating testosterone levels.

##### 3. [[Androgenetic Alopecia]]
DHT is the primary androgen responsible for male pattern baldness in genetically susceptible individuals. Finasteride is also utilized in lower doses to halt or reverse hair loss by minimizing DHT production in the scalp.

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
