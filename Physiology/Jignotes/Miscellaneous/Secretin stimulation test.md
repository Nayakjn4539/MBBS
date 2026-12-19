---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1525
---
# Secretin stimulation test

### **Physiological Basis of [[Secretin]]**
Secretin is a peptide hormone synthesized and released by the S cells of the upper small intestine (primarily the [[Parts of GI System|duodenum]]) in response to the presence of acidic chyme. 
*   **Action on Pancreas:** It acts via the adenylate cyclase-[[Adenylyl Cyclase-cAMP System|cAMP]] pathway to stimulate the duct epithelial cells of the [[exocrine pancreas]], causing a copious secretion of [[pancreatic juice]] rich in water and bicarbonate.
*   **Action on Stomach:** It normally inhibits gastric acid secretion and delays [[gastric emptying]].

The **Secretin stimulation test** harnesses these physiological principles to evaluate both gastric and pancreatic pathologies in a clinical setting. 

---

### **1. Secretin Test for Gastric Function (Diagnosis of [[Zollinger-Ellison syndrome]])**

The secretin provocative test is the most reliable method to differentiate hypergastrinemia caused by a gastrinoma from other causes of elevated [[gastrin]].

#### **Clinical Rationale**
*   **Normal Physiology:** In a healthy individual or in cases of standard [[peptic ulcer disease]], intravenous secretin either suppresses or has no effect on the release of gastrin from antral G cells. 
*   **Pathology:** In a patient with a gastrinoma (a neuroendocrine tumor characteristic of Zollinger-Ellison syndrome), the tumor cells exhibit a paradoxical response, causing a massive surge in gastrin release when exposed to secretin.

#### **Test Procedure & Interpretation**
1.  **Administration:** A baseline fasting serum gastrin level is drawn.
2.  **Injection:** An intravenous injection of secretin is administered at a dose of **1 U/kg body weight**.
3.  **Measurement:** Serum gastrin levels are measured at specific intervals (usually 2, 5, 10, and 15 minutes post-injection).
4.  **Diagnostic Criteria:** If the serum gastrin level rises by **more than 50% of the basal value** within 5 to 15 minutes, it is highly diagnostic of Zollinger-Ellison syndrome. This paradoxical spike does not occur in other conditions associated with hypergastrinemia.

> [!warning] Diagram Alert
> Flowchart demonstrating the steps of the secretin provocative test and the divergent gastrin responses between normal patients and those with a gastrinoma

---

### **2. Secretin Test for Pancreatic Exocrine Function**

The secretin test is also utilized to directly assess the secretory capacity of the exocrine pancreas, which is crucial for identifying conditions like [[chronic pancreatitis]] or other forms of pancreatic deficiency.

#### **Clinical Rationale**
When an exogenous dose of secretin is administered, it maximally stimulates the pancreatic ducts to produce a high-volume, alkaline secretion. By aspirating and analyzing this fluid via a duodenal tube, the functional mass of the exocrine pancreas can be evaluated.

#### **Test Procedure & Expected Results**
1.  **Administration:** Intravenous secretin (e.g., 12.5 U/kg IV) is administered.
2.  **Response Analysis:** Pancreatic secretion is collected and analyzed for volume and electrolyte composition over a period of time.
3.  **Physiological Changes Observed:**
    *   **Volume:** Rapid and massive increase in the volume of pancreatic juice.
    *   **Bicarbonate ($HCO_3^-$):** Concentration increases significantly, rendering the juice highly alkaline.
    *   **Chloride ($Cl^-$):** Concentration exhibits a *reciprocal fall* as bicarbonate secretion rises.
    *   **[[Pancreatic amylase|Amylase]] / Enzymes:** The absolute concentration of amylase falls rapidly. This occurs strictly due to the massive *dilution* by the high volume of water, not a decrease in total enzyme output.

#### **Pathological Interpretation**
*   If the total volume and bicarbonate concentration fail to rise appropriately following secretin administration, it indicates a structural or functional impairment of the pancreatic duct cells (e.g., chronic pancreatitis, [[cystic fibrosis]]).

> [!warning] Diagram Alert
> Line graph showing reciprocal changes in chloride and bicarbonate concentrations in pancreatic juice, along with falling amylase concentration, following IV secretin administration

---

### **Summary of Secretin Test Outcomes**

| Organ System Evaluated | Target Disease | Parameter Measured | Normal Response | Pathological (Positive) Diagnostic Response |
| :--- | :--- | :--- | :--- | :--- |
| **Stomach** | Zollinger-Ellison syndrome | Serum gastrin levels | Decrease or no change | $>50\%$ increase in basal gastrin within 5-15 mins |
| **Pancreas** | Chronic pancreatitis / Pancreatic deficiency | Pancreatic juice volume & bicarbonate | Huge increase in volume and bicarbonate | Reduced volume and/or failure of bicarbonate to rise |

---

### **Mnemonics for Secretin Effects**

*   **To remember the Pancreatic Action:** 
    *   *"**S**ecretin **S**ecretes **S**weet **S**treams"* 
    *   **(S)**ecretin stimulates a massive **(S)**tream of water and **(S)**weet (alkaline/bicarbonate) juice from the pancreas.
*   **To remember the Gastrinoma Paradox:**
    *   *"**S**ecretin **S**timulates **Z**ollinger-**E**llison"* 
    *   Instead of suppressing acid mechanisms, **(S)**ecretin paradoxically **(S)**timulates gastrin release in **(Z)-(E)** syndrome.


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
