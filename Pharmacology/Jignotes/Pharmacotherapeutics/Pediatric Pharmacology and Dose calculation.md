---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacotherapeutics
up: 47
---

# Pediatric Pharmacology and Dose calculation

## Pediatric Pharmacology

Children, especially neonates and infants, cannot be considered merely as "small adults". They exhibit profound physiological differences that significantly alter the pharmacokinetic handling of medications. 

> [!warning] Diagram Alert
> Flowchart illustrating the physiological differences in Absorption, Distribution, Metabolism, and Excretion in a pediatric patient compared to an adult

### Pharmacokinetic Alterations in Children (ADME)

*Mnemonic to remember Neonatal Pharmacokinetic differences:* **L-I-M-P**
*   **L** – **L**ower gastric acidity and glomerular filtration rate
*   **I** – **I**mmature hepatic drug metabolizing system
*   **M** – **M**ore permeable Blood-Brain Barrier
*   **P** – **P**ermeable thin infant skin

#### 1. Drug Absorption
*   **Oral Route:** Drug absorption in infants may be altered due to lower gastric acidity and a slower intestinal transit time.
*   **Topical Route:** Transdermal absorption is faster and more extensive because the infant skin is extremely thin and highly permeable.
*   **Rectal Route:** Rectal absorption is rapid and highly predictable in infants and young children.
    *   *Clinical Application:* Rectal [[Anticonvulsants#Diazepam|diazepam]] solution is effectively used to control febrile seizures in children under 5 years of age.

#### 2. Drug Distribution
*   **Body Water:** Infants have a higher percentage of [[total body water]], which increases the [[volume of distribution]] for water-soluble drugs.
*   **Blood-Brain Barrier (BBB):** The blood-brain barrier is immature and far more permeable in newborns compared to adults.
    *   *Clinical Consequence:* Drugs and endogenous substances attain higher concentrations in the [[central nervous system]] (CNS). For example, the easy entry of [[Bilirubin Metabolism\|unconjugated bilirubin]] into the brain can lead to [[Pre-Hepatic Jaundice|kernicterus]] in premature infants.

#### 3. Drug Metabolism
*   The hepatic drug metabolizing system is inadequate and poorly developed in newborns.
*   *Clinical Consequence:* The inability to adequately conjugate and metabolize certain drugs leads to severe toxicity. A classic example is [[chloramphenicol]] toxicity, which accumulates and leads to the fatal gray baby syndrome in neonates.

#### 4. Drug Excretion
*   Newborns have a very low glomerular filtration rate (GFR) and immature renal tubular transport mechanisms.
*   The plasma half-life (t½) of drugs excreted via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] (e.g., [[gentamicin]]) and [[tubular secretion]] (e.g., penicillin) is prolonged by 3 to 5 times in the neonatal period.
*   **Maturation Timeline:**
    *   Glomerular filtration reaches adult functional rates by approximately 5 months of age.
    *   Renal tubular secretion capacity takes about 7 months to mature.

### Pediatric Dose Calculation

Because of the unique pharmacokinetic parameters discussed above, infant doses must ideally be learned as specific established regimens rather than strictly derived from adult formulas. However, when standard pediatric doses are not explicitly available, various parameters are utilized to estimate the required dose safely.

#### Most Accurate Method: Body Surface Area (BSA)
*   Calculation based on body surface area is considered the most accurate method for determining drug dosage in children. This is because BSA correlates closely with physiological parameters such as [[cardiac output]], renal blood flow, and glomerular filtration rate.
*   Body surface area can be calculated using standard formulas or obtained directly from a nomogram. Though highly accurate (and mandatory for anticancer drugs), its routine everyday use can be cumbersome.

#### Body Weight and Age-Based Estimations
While formulas exist, using standardized tables based on percentile weights offers a safer baseline for scaling an adult dose.

**Table: Average Dose Percentage Based on 50th Percentile Body Weight**

| Age | Body Weight (Boys) | Body Weight (Girls) | Percentage of Adult Dose |
| :--- | :--- | :--- | :--- |
| Newborn | 3.5 kg | 3.4 kg | 12.5% |
| 1 month | 4.8 kg | 4.5 kg | 15% |
| 3 months | 6.4 kg | 5.8 kg | 18% |
| 6 months | 8.1 kg | 7.4 kg | 22% |
| 1 year | 10.5 kg | 9.7 kg | 25% |
| 3 years | 14.3 kg | 13.8 kg | 33% |
| 5 years | 18.5 kg | 18.2 kg | 40% |
| 7 years | 23.1 kg | 22.9 kg | 50% |
| 9 years | 28.7 kg | 29.1 kg | 60% |
| 12 years | 40.7 kg | 41.8 kg | 75% |

*Note: Premature babies and neonates require highly individualized therapeutic drug monitoring due to the extreme variability and immaturity of their organ systems.*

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
