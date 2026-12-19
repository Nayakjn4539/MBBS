---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 593
---

# Drugs for PSVT

# Paroxysmal Supraventricular Tachycardia (PSVT)

PSVT is a common cardiac arrhythmia characterized by a rapid heart rate of 150–200 beats/min and a 1:1 A-V conduction. It typically arises from the atrium due to a reentry circuit involving the AV node. The primary goal of pharmacotherapy is to block the AV node to prevent electrical conduction from reaching the ventricles.

### Initial Non-Pharmacological Management
Before administering drugs, the first-line initial management is a carotid massage. This physical maneuver induces vagal stimulation, which naturally leads to an AV block to terminate the arrhythmia. 

### Pharmacological Management (Acute Attack)

If non-pharmacological methods fail, intravenous drugs are administered. 

**Mnemonic:** Remember the order of preference and drug classes using **ABCD**.
*   **A** - [[Adenosine]] (Drug of Choice)
*   **B** - Beta blockers 
*   **C** - [[Calcium Channel Blockers]] 
*   **D** - [[Digoxin]]

#### 1. Adenosine (Drug of Choice)
*   **Status:** It is the primary drug of choice for the acute termination of a PSVT attack.
*   **Pharmacokinetics:** It is the shortest-acting antiarrhythmic drug, with a half-life of only 1-10 seconds.
*   **Administration:** Because of its extremely short half-life, it must be administered as a rapid intravenous push.
*   **Adverse Effects:** Patients often experience transient asystole, flushing, and bronchoconstriction.
*   **Contraindications:** It is absolutely contraindicated in patients with [[bronchial asthma]] or chronic obstructive pulmonary disease (COPD) due to its bronchoconstrictive properties.

#### 2. Beta Blockers
*   Intravenous beta blockers like esmolol are fast-acting, highly effective, and carry a lower toxicity profile for rapid ventricular rate control.
*   Like adenosine, they carry a risk of bronchoconstriction and should be avoided in asthmatics.

#### 3. Calcium Channel Blockers (CCBs)
*   Non-dihydropyridine CCBs, specifically verapamil and diltiazem, are excellent alternatives for controlling the heart rate.
*   **Special Indication:** They become the preferred agents for terminating acute PSVT if the patient has a history of [[asthma]] or [[Chronic Bronchitis|COPD]] (since adenosine and beta blockers are contraindicated).

#### 4. Digoxin
*   **Mechanism:** It increases vagal tone and depresses conduction through the A-V node or the ectopic focus to terminate the arrhythmia.
*   **Special Indication:** It is the preferred agent when PSVT is accompanied by chronic [[Heart failure|congestive heart failure]]. 
*   **Drawbacks:** It is rarely used as a first-line agent because it is very slow to act (taking 1 to 6 hours even after IV injection) and is generally less effective than the other available classes.

### Prophylaxis and Long-Term Management

While adenosine is excellent for acute termination, it is useless for prevention.
*   **Verapamil** is considered the drug of choice for the prophylaxis of PSVT and the chronic management of sustained supraventricular tachycardia.

### Clinical Scenario Summary Table

| Clinical Scenario | Preferred Drug / Intervention |
| :--- | :--- |
| **Initial acute step** | Carotid massage |
| **Acute attack (General)** | IV Adenosine |
| **Acute attack with concurrent Asthma/COPD** | IV Verapamil or Diltiazem |
| **Acute attack with concurrent CHF** | IV Digoxin |
| **Long-term prophylaxis** | Oral Verapamil |

> [!warning] Diagram Alert
> flowchart showing the management algorithm of acute PSVT highlighting the ABCD drugs and patient specific contraindications like asthma and CHF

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
