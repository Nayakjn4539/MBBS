---
status: pending
tags: []
subject: Gynaecology
topic: Sexual Development And Variations
up: 63
---
# Psychological Sex

### Psychological Sex (Gender Identity)

**Psychological Sex**, widely referred to in modern medical terminology as **Gender Identity**, represents the final stage in the cascade of sexual development. It is defined as an individual's deep, internal sense of being male, female, or an alternative gender. Unlike [[Chromosomal Sex]] or [[Gonadal Sex]], which are biological facts established at fertilization and embryogenesis respectively, psychological sex is a complex neuropsychological construct.

### Determinants of Sexual Identity
Sexual differentiation occurs in a sequential manner. Psychological sex is the culmination of these biological processes interacting with environmental factors.

| Level of Sex | Determinant | Characteristics |
| :--- | :--- | :--- |
| **Genetic Sex** | Karyotype | Established at fertilization (XX or XY). |
| **Gonadal Sex** | SRY Gene / TDF | Differentiation into Testes or Ovaries (~6-7 weeks). |
| **Phenotypic Sex** | Hormones (AMH, Testosterone) | Development of internal and external genitalia. |
| **Psychological Sex** | Brain Differentiation & Social Rearing | The subjective sense of self (Gender Identity). |

### Factors Influencing Psychological Sex

The formation of Gender Identity is multifactorial, involving a interplay between "nature" (biology) and "nurture" (upbringing).

#### 1. Biological Factors (Brain Sexual Differentiation)
*   **Prenatal Hormone Exposure:** The fetal brain is sexually differentiated under the influence of sex steroids, primarily **[[Testosterone]]** and its metabolites.
    *   **Masculinization:** Exposure of the fetal brain to androgens (specifically during critical windows) organizes neural pathways in a male pattern.
    *   **Feminization:** In the absence of significant androgen exposure, the brain develops in a female pattern.
*   **Genetic Factors:** Genes on the sex chromosomes may have direct effects on brain development independent of hormones.

#### 2. Environmental Factors (Sex of Rearing)
*   **Assignment at Birth:** The sex assigned at birth (based on the appearance of [[External Genitalia]]) sets the trajectory for socialization.
*   **Reinforcement:** Social interactions, parental expectations, and cultural norms reinforce the assigned gender role.
*   **Critical Period:** Gender identity is typically well-established by the age of **2 to 3 years** and is generally considered difficult to change after this period, although plasticity exists.

### Sexual Variations and Psychological Sex
The study of **Disorders of Sex Development (DSD)** provides critical insight into the biological underpinnings of psychological sex. Discrepancies between chromosomal, gonadal, and phenotypic sex can impact gender identity.

#### Clinical Scenarios and Expected Gender Identity

| Condition | Karyotype | Gonads | Phenotype | Psychological Sex (Typical) |
| :--- | :--- | :--- | :--- | :--- |
| **Androgen Insensitivity Syndrome (AIS)** | 46, XY | Testes | Female | **Female**. Despite XY karyotype and testes, the brain (like the body) is insensitive to androgens. The brain is not masculinized. |
| **Congenital Adrenal Hyperplasia (CAH)** | 46, XX | Ovaries | Virilized | **Female**. Most identify as female, though there is a higher rate of male-typical play behavior and bisexuality/homosexuality compared to controls due to prenatal androgen exposure. |
| **[[5-Alpha Reductase Deficiency]]** | 46, XY | Testes | Ambiguous | **Variable (Often Male)**. Often raised as female due to ambiguous genitalia. At puberty, testosterone surge causes virilization. Many (approx. 60%) transition to a **Male** gender identity, suggesting the power of testosterone imprinting on the brain. |
| **Swyer Syndrome** (Pure Gonadal Dysgenesis) | 46, XY | Streak | Female | **Female**. Lack of gonadal hormones leads to a female phenotype and identity. |
| **[[Turner Syndrome]]** | 45, X0 | Streak | Female | **Female**. Typically female gender identity. |

> **Note on 5-Alpha Reductase Deficiency:** This condition highlights the concept of **"Imprinting"** of the brain by testosterone in utero, which may override the sex of rearing (female) when the pubertal testosterone surge occurs.

### Components of Psychosexual Identity
While Psychological Sex (Gender Identity) is the core, it is related to but distinct from other components:

1.  **Gender Identity**: "I am male/female." (The core psychological sex).
2.  **Gender Role**: "I act male/female." The public expression of gender identity through behavior, clothing, and mannerisms expected by society.
3.  **Sexual Orientation**: "I am attracted to..." The pattern of romantic or sexual attraction (heterosexual, homosexual, bisexual, asexual).

### Management Considerations in DSD
When managing newborns with **[[Ambiguous Genitalia]]**, the potential future psychological sex is a primary concern.

*   **Old Approach:** Emphasis was purely on surgical feasibility (create genitalia that look "normal") and sex of rearing, assuming nurturing would override nature.
*   **Current Approach:** Acknowledges the role of **prenatal brain masculinization**.
    *   Assignment is based on the most likely future gender identity (diagnosis-dependent).
    *   **Fertility potential** and **sexual function** are prioritized over cosmetic appearance alone.
    *   In 46, XY DSDs with functional androgen receptors (e.g., 5-alpha reductase deficiency), a male assignment is often considered even if genitalia are underdeveloped, due to the high likelihood of male identity later in life.
    *   In **Complete Androgen Insensitivity**, female assignment is mandatory as the brain and body cannot respond to androgens.

---
> [!warning] Diagram Alert
> Flowchart showing the differentiation of sex. 1. Chromosomal Sex (XX vs XY) -> 2. Gonadal Sex (Ovaries vs Testes) -> 3. Hormonal Sex (Estrogen vs Testosterone/AMH) -> 4. Phenotypic Sex (Genitalia) -> 5. Psychological Sex (Brain differentiation + Rearing).

### Mnemonic for Components of Sexual Identity
**"C G P P"**
*   **C**hromosomal (The Blueprint)
*   **G**onadal (The Factory)
*   **P**henotypic (The Appearance)
*   **P**sychological (The Feeling/Identity)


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
