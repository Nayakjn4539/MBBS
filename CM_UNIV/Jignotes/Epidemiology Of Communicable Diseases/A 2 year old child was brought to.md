---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 138
---

# A 2 year old child was brought to

### **Assessment, Classification, and Treatment of Diarrhea in a 2-Year-Old Child (IMNCI Guidelines)**

When a 2-year-old child presents with diarrhea, the IMNCI (Integrated Management of Neonatal and Childhood Illness) approach follows a highly structured triage system: **Assess $\rightarrow$ Classify $\rightarrow$ Treat**. 

> [!warning] Diagram Alert
> Flowchart demonstrating the IMNCI step-by-step approach to assess, classify, and treat diarrhea and dehydration in a 2-year-old child

---

### **1. ASSESS the Child**
First, determine the duration and characteristics of the diarrhea, followed by a focused clinical examination to assess the degree of fluid loss.

**A. Ask the Mother (History)**
*   *For how long* has the child had diarrhea? (Checks for persistent diarrhea >14 days)
*   *Is there blood in the stool?* (Checks for dysentery)

**B. Look and Feel (Examination)**
Assess the child for the four cardinal signs of dehydration:
1.  **General Condition:** Is the child lethargic or unconscious? Or restless and irritable?
2.  **Eyes:** Are the eyes sunken?
3.  **Offer Fluid (Thirst):** Is the child not able to drink or drinking poorly? Or drinking eagerly and thirsty?
4.  **Skin Pinch:** Pinch the skin of the abdomen. Does it go back:
    *   *Very slowly* (longer than 2 seconds)?
    *   *Slowly*?
    *   *Immediately*?

> **💡 Mnemonic to remember Dehydration Signs:**
> **SLED** (*Santa Loves Extra Drinks!*)
> *   **S**kin pinch (Slow or very slow)
> *   **L**ethargic / unconscious OR Restless / irritable
> *   **E**yes sunken
> *   **D**rinking poorly OR Drinking eagerly

---

### **2. CLASSIFY the Diarrhea**
Based on the assessment, the illness is classified into color-coded categories indicating the severity and urgency of treatment.

#### **A. Classification Based on Dehydration**
| Color Code | Classification | Diagnostic Criteria (Any TWO of the following signs) |
| :--- | :--- | :--- |
| **<span style="color:pink">PINK</span>** | **SEVERE DEHYDRATION** | • Lethargic or unconscious<br>• Sunken eyes<br>• Not able to drink or drinking poorly<br>• Skin pinch goes back *very slowly* (>2 seconds) |
| **<span style="color:orange">YELLOW</span>** | **SOME DEHYDRATION** | • Restless, irritable<br>• Sunken eyes<br>• Drinks eagerly, thirsty<br>• Skin pinch goes back *slowly* |
| **<span style="color:green">GREEN</span>** | **NO DEHYDRATION** | • Not enough signs to classify as "Some" or "Severe" dehydration |

#### **B. Classification Based on Duration & Blood**
| Condition | Classification | Criteria |
| :--- | :--- | :--- |
| **Diarrhea $\ge$ 14 Days** | **<span style="color:pink">SEVERE PERSISTENT DIARRHEA</span>** | Dehydration is present. |
| | **<span style="color:orange">PERSISTENT DIARRHEA</span>** | No dehydration is present. |
| **Blood in Stool** | **<span style="color:orange">DYSENTERY</span>** | Blood visibly present in stool. |

---

### **3. TREAT the Child**
Treatment is strictly based on the classification achieved above. Since the child is exactly **2 years old**, age-specific dosages must be applied.

#### **Treatment for Dehydration**
*   **<span style="color:pink">SEVERE DEHYDRATION (Plan C)</span>**: *Medical Emergency!*
    *   Give IV fluids immediately (Ringer’s Lactate is preferred). 
    *   **Age-specific IV Fluid calculation for 2-year-old (Total 100 ml/kg):**
        *   First give **30 ml/kg** in **30 minutes**.
        *   Then give **70 ml/kg** in **2.5 hours**.
    *   If the child can drink, give ORS by mouth while the IV drip is being set up.
    *   Reassess every 1-2 hours. If hydration is not improving, run the IV drip faster.
    *   If there is a cholera outbreak in the area, give an appropriate oral antibiotic once the child is alert.

*   **<span style="color:orange">SOME DEHYDRATION (Plan B)</span>**: *Clinic-based Rehydration*
    *   Give ORS in the clinic over a **4-hour period**. 
    *   **Amount:** For a 2-year-old (approx. 11-15.9 kg), give **800 – 1200 ml** of ORS in the first 4 hours. 
    *   Show the mother how to give frequent small sips from a cup. 
    *   After 4 hours, reassess the child and classify dehydration again. If improved, shift to Plan A.
    *   Give Zinc supplements.

*   **<span style="color:green">NO DEHYDRATION (Plan A)</span>**: *Home-based Management*
    *   Teach the mother the **4 Rules of Home Treatment**:
        1.  **Give extra fluid:** 100 to 200 ml of ORS or home-based fluids after *each* loose stool.
        2.  **Give Zinc supplements:** 1 tablet (20 mg) daily for 14 days.
        3.  **Continue feeding:** Do not withhold food; give nutrient-rich meals to prevent malnutrition.
        4.  **When to return:** Instruct to return immediately if the child develops bloody stool, drinks poorly, gets sicker, or vomits repeatedly.

#### **Treatment for Special Classifications**
*   **Severe Persistent Diarrhea:** Treat dehydration first (unless another severe classification prevents it), then **refer urgently** to a hospital.
*   **Persistent Diarrhea:** Advise the mother on specific feeding for persistent diarrhea. Give multivitamins and minerals (including Zinc) for 14 days. Follow up in 5 days.
*   **Dysentery:** Give an oral antibiotic recommended for *Shigella* in your area (e.g., Ciprofloxacin for 3 days). Follow up in 3 days.

---

> **🩺 CLINICAL RELEVANCE:**
> *   **<u>New Low-Osmolarity ORS:</u>** Standard WHO ORS now has a total osmolarity of **245 mOsm/L** (Sodium 75 mEq/L). This prevents hypernatremia, decreases stool output by 20%, and reduces the need for unscheduled IV therapy by 33%.
> *   **<u>The Magic of Zinc:</u>** Prescribing Zinc (20 mg/day for 14 days) is non-negotiable. Zinc regenerates the intestinal epithelium, increases water/electrolyte absorption, reduces the current episode's duration/severity, and *protects the child against future diarrhea and pneumonia episodes for the next 3 months*.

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
