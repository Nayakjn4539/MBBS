---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 190
---

# Fever without focus in an infant - 1 month to 3 months

### Fever Without Focus in an Infant (1 to 3 Months)

**Overview and Clinical Challenges**
* The vast majority of young children who present with fever without apparent focus are suffering from self-limiting viral infections.
* Despite this, a careful evaluation is critical because a subset of these infants will have a serious bacterial infection (SBI).
* In the specific age group of 1 to 3 months, clinical assessment is notoriously deceptive. Neither the apparent degree of toxicity nor the absolute degree of fever is a reliable indicator for predicting an underlying SBI.

**Laboratory Evaluation for Serious Bacterial Infection**
* Because clinical signs alone are unreliable, a combined clinical and laboratory approach is mandatory to effectively screen out an SBI in this age group.
* Key laboratory abnormalities that serve as gross pointers toward an SBI include:
  * Positive [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] ([[C-Reactive Protein|CRP]])
  * [[Leukocytosis]]
  * Relative thrombocytosis

**Management and Empirical Therapy**
* **Empirical antibiotic therapy**: The initiation of empirical antibiotics is strongly indicated for very young infants (< 3 months of age) presenting with [[fever]]. This is because a life-threatening serious bacterial infection cannot be definitively ruled out based purely on clinical grounds.

**Overlap with IMNCI Guidelines (Infants up to 2 Months)**
For the younger portion of this cohort (up to 2 months of age), the Integrated Management of Neonatal and Childhood Illness ([[Acute Respiratory Infections Control Program|IMNCI]]) guidelines mandate strict and immediate protocols:
* Fever (axillary temperature of 37.5°C or above, or feeling hot to touch) is an uncommon finding in this age range and may be the *only* presenting sign of a serious bacterial infection.
* Any young infant with a fever is automatically classified as having a possible serious bacterial infection or very severe disease.
* **Immediate Management Actions:**
  1. Administer the first dose of appropriate intramuscular antibiotics (commonly [[ampicillin]] and [[gentamicin]]).
  2. Treat to prevent low blood sugar ([[Hypoglycemia in neonate|hypoglycemia]]).
  3. Ensure the infant is kept warm to prevent [[hypothermia]] during transport.
  4. Perform an **urgent referral** to a hospital facility.
* Additional danger signs to evaluate alongside fever include convulsions, fast breathing (60 breaths per minute or more), severe chest indrawing, grunting, bulging fontanelle, and being lethargic or unconscious.

> [!warning] Diagram Alert
> Flowchart detailing the clinical and laboratory screening steps, followed by the empirical antibiotic management and referral pathway for a 1-3 month old infant presenting with fever without focus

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
