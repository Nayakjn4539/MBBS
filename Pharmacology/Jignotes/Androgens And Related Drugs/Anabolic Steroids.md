---
status: pending
tags: []
subject: Pharmacology
topic: Androgens And Related Drugs
up: 285
---
# Anabolic Steroids

**Overview**
Anabolic steroids are synthetic derivatives of [[testosterone]] specifically designed to maximize anabolic properties—such as the promotion of protein synthesis and an increase in muscle mass—while minimizing unwanted androgenic or virilizing effects. While endogenous testosterone has a potent anabolic effect, its clinical application for tissue building is severely limited by its strong androgenic actions, with a natural anabolic to androgenic ratio of 1:1. 

**Mechanism of Action**
Like other [[androgens]], anabolic steroids diffuse into target cells and bind to specific intracellular nuclear receptors. The newly formed receptor-ligand complexes migrate to the nucleus, where they modulate gene transcription. This process directly stimulates protein synthesis, increases lean body mass, and promotes a positive [[nitrogen balance]]. 

> [!warning] Diagram Alert
> Flowchart illustrating the intracellular mechanism of action of anabolic steroids binding to nuclear receptors and altering gene transcription to induce protein synthesis

**Commonly Used Agents**
*Mnemonic to remember common oral and injectable anabolic steroids: **NOSE-M***
*   **N** - Nandrolone (administered intramuscularly as nandrolone decanoate or nandrolone phenylpropionate)
*   **O** - Oxandrolone (oral)
*   **S** - Stanozolol (oral)
*   **E** - Ethylestrenol (oral)
*   **M** - Methandienone (oral/i.m.) and Oxymetholone

*Note:* In the realm of illicit sports doping, underground chemists frequently develop unapproved new chemical derivatives called designer steroids, such as tetrahydrogestrinone (THG), to deliberately evade detection algorithms.

### Therapeutic Uses
The legitimate medical use of anabolic steroids has narrowed over time due to the advent of more targeted therapies, but they are still utilized in the following clinical scenarios:

| Indication | Description |
| :--- | :--- |
| **Catabolic states** | Administered during recovery from acute illnesses, severe trauma, extensive burns, or major surgery to reverse nitrogen loss and improve patient appetite and well-being. |
| **Chronic wasting conditions** | Used to combat severe weight loss and muscle depletion associated with advanced [[Molecualr Basis of Cancer\|cancer]] or the [[human immunodeficiency virus]] (HIV). |
| **[[Definition and Classification of Anemia\|Anaemia]]** | Can stimulate red blood cell production in carefully selected patients suffering from hypoplastic anaemia, haemolytic anaemia, and malignancy-associated anaemia (although modern [[erythropoietin]] therapy is now highly preferred). |
| **[[Osteoporosis]]** | Occasionally utilized for senile osteoporosis in elderly males and bone loss due to prolonged immobilization, though [[bisphosphonates]] remain the primary standard of care. |
| **Suboptimal growth** | Controversial use in young boys to induce brief spurts of linear growth; therapy exceeding 6 months is avoided to prevent premature closure of the epiphyses and permanent stunting. |

### Misuse in Sports
Anabolic steroids are notoriously abused by athletes and bodybuilders seeking rapid enhancements in lean body mass, muscle strength, and physical endurance. 
*   Because athletes typically use these drugs extensively during training phases to build long-term structural changes, rather than exclusively on race days, strict out-of-competition testing is required. 
*   Anabolic steroids are a central target of the athletic "dope test," which increasingly relies on sophisticated isotope ratio techniques to distinguish synthetic compounds from naturally occurring endogenous steroids.

### Adverse Effects
Despite being synthesized to limit virilization, anabolic steroids still possess a toxicity profile largely identical to that of standard androgens.

*   **Virilization in Females:** Development of acne, excess body and facial hair ([[hirsutism]]), irreversible deepening of the voice, decreased breast size, and severe menstrual irregularities.
*   **Hepatic Toxicity:** Cholestatic jaundice and a heightened risk of hepatic carcinoma are distinctly associated with **17-α-alkylated compounds** (e.g., stanozolol, oxymetholone, and methyltestosterone). Parenteral esters like nandrolone avoid this specific toxicity.
*   **Cardiovascular & Metabolic Derangements:** A highly atherogenic shift in the [[Lipid Metabolism And Transport|lipid profile]], characterized by lowered [[High Density Lipoprotein|high-density lipoprotein]] (HDL) and elevated [[Low-Density Lipoproteins|low-density lipoprotein]] (LDL). These drugs also promote salt retention and fluid accumulation, exacerbating [[edema]] in susceptible individuals. 
*   **Endocrine Disruption in Males:** Profound suppression of the hypothalamic-pituitary-gonadal axis leads to oligozoospermia, infertility, and progressive [[testicular atrophy]]. Paradoxically, males may develop gynaecomastia resulting from the peripheral conversion of these steroids into [[estrogens]].
*   **Complications in Children:** Can induce [[precocious puberty]], premature sexual behavior, and stunting of ultimate adult height secondary to early [[epiphyseal closure]].

### Contraindications
The administration of anabolic steroids is absolutely contraindicated in the presence of:
*   Carcinoma of the prostate
*   Male breast cancer
*   Pregnancy (due to severe risks of masculinization of the female [[Human Chorionic Gonadotropin|fetus]])
*   Pre-existing [[Chronic Liver Disease|liver disease]] or kidney disease
*   Elderly males (>65 years) and patients with underlying coronary artery disease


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
