---
status: pending
tags: []
subject: Anesthesia
topic: Superspecialty And Subspecialty Management
up: 196
---

# Anesthesia in Breastfeeding Mothers

### General Guidelines for Post-Anesthesia Breastfeeding
The approach to breastfeeding following anesthesia has evolved significantly, shifting away from overly restrictive practices toward encouraging early resumption of maternal-infant bonding and feeding. 

*   **Immediate Resumption:** Current recommendations generally support immediate postanesthesia breastfeeding as soon as the mother is awake, alert, and capable of safely holding her baby.
*   **The "Pump and Dump" Myth:** The traditional advice provided by some anesthesia providers to "pump and dump" breast milk for 24 hours after general anesthesia is now considered outdated for most standard intravenous drugs. 
*   **Surgical Extent Considerations:** Depending on the magnitude of the surgery and the specific pharmacological profile of the drugs used, guidelines may be nuanced:
    *   **Minor Surgeries:** Short-acting drugs are typically not secreted in breast milk in clinically significant amounts. Breastfeeding can generally be safely continued after 4 to 10 hours.
    *   **Major Surgeries:** If drugs that are significantly secreted into breast milk are utilized during major procedures, expressing (pumping) breast milk for 24 hours post-surgery may occasionally be advised to minimize neonatal exposure.

### Safety Profile of Specific Anesthetic Agents
Most intravenous drugs administered intraoperatively have minimal, if any, adverse clinical effects on the breastfeeding neonate. However, the choice of agents requires careful selection.

| Drug / Class | Safety Profile & Clinical Considerations |
| :--- | :--- |
| **Propofol** | **Highly Safe** <br> • The amount of propofol secreted into breast milk is extremely low. <br> • It is considered an excellent and safe choice for induction and maintenance of anesthesia in lactating mothers. |
| **Ketamine** | **Caution Advised** <br> • There is currently a lack of definitive clinical data regarding the transfer of ketamine into breast milk and its subsequent effects on the neonate. |
| **Local Anesthetics** | **Safe** <br> • Agents like bupivacaine, ropivacaine, and lidocaine are heavily utilized for regional anesthesia and labor analgesia with excellent safety profiles. They do not necessitate interruption of breastfeeding. |

### Opioids and Breastfeeding
Opioids require special attention in the lactating mother because they readily transfer into breast milk. Neonates, especially premature ones, have immature hepatic conjugation pathways and decreased renal clearance, making them highly susceptible to central nervous system (CNS) and respiratory depression.

*   **Meperidine (Pethidine):** *Strongly discouraged.* Meperidine has a prolonged half-life in neonates (13 to 23 hours) and is metabolized into an active neurotoxic metabolite, **normeperidine**. The accumulation of this metabolite in the neonate is associated with decreased Apgar scores, prolonged time to sustained respiration, abnormal neurobehavior, and specific **difficulty in initiating breastfeeding**.
*   **Morphine and Hydromorphone:** Use with caution. These should be administered to a lesser extent than short-acting alternatives, as they can affect the neonate. Morphine metabolizes into morphine-6-glucuronide (an active metabolite) and has a longer half-life in neonates, which can cause profound neonatal sedation and respiratory depression.
*   **Short-Acting Opioids (Fentanyl/Remifentanil):** Preferred over long-acting opioids due to their rapid redistribution and elimination, posing a significantly lower risk of cumulative neonatal depression.

### Preoperative Fasting Guidelines for the Breastfed Infant
When the *infant* (rather than the mother) is the patient scheduled for surgery, strict preoperative fasting guidelines must be enforced to reduce the risk of pulmonary aspiration of acidic gastric contents. Breast milk has a different gastric emptying profile compared to clear liquids or formula.

*   **Breast Milk Fasting Time:** Infants must fast from breast milk for a minimum of **4 hours** prior to the induction of anesthesia.

**Mnemonic: The "2-4-6-8" Fasting Rule**
*Easy way to remember preoperative fasting times for pediatric and adult patients:*
*   **2** hours: Clear liquids (water, pulp-free juice)
*   **4** hours: **Breast milk**
*   **6** hours: Infant formula, non-human milk, or a light meal (e.g., dry toast)
*   **8** hours: Heavy, fatty, or fried meal (meat)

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
