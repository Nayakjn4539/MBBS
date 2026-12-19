---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 212
---

# Environmental risk factors for cancers

Environmental factors are generally held responsible for **80 to 90 percent** of all human cancers. Because these factors are largely extrinsic, a significant proportion of these cancers are theoretically preventable.

**Mnemonic to remember the major categories of Environmental Risk Factors:**
<u>**T**</u>he <u>**A**</u>cute <u>**D**</u>octor <u>**O**</u>rdered <u>**V**</u>ery <u>**C**</u>areful <u>**R**</u>adiation!
*   **T**obacco
*   **A**lcohol
*   **D**ietary Factors
*   **O**ccupation
*   **V**iruses & Parasites
*   **C**ustoms and Lifestyles
*   **R**adiation & Pollution

### **1. Tobacco**
*   Tobacco in various forms (smoking, chewing) is the **major environmental cause** of cancers of the lung, larynx, mouth, pharynx, esophagus, bladder, pancreas, and probably the kidney.
*   It is estimated that cigarette smoking is responsible for more than one million premature deaths each year globally.

### **2. Alcohol**
*   Excessive intake of alcoholic beverages is strongly associated with **esophageal and liver cancer**.
*   Studies suggest that *beer consumption* is specifically associated with an increased risk of **rectal cancer**. 
*   Alcohol has a synergistic effect with tobacco in the causation of oral cancers.

### **3. Dietary Factors**
A variety of dietary factors, including macro-nutrients, food additives, and contaminants, are deeply implicated in cancer etiology.

| **Dietary Factor** | **Associated Cancer** |
| :--- | :--- |
| Smoked fish | Stomach cancer |
| Lack of dietary fibre | Intestinal/Colon cancer |
| Beef (red meat) consumption | Bowel cancer |
| High-fat diet | Breast and colon cancer |
| Food additives (e.g., Nitrosamines) | Gastric carcinoma |
| Saccharin and cyclamate | Bladder cancer (weak carcinogens) |

### **4. Occupational Exposures**
Occupational exposures account for roughly 1% to 5% of all human cancers. The risk of occupational exposure is heavily increased if the individual also smokes cigarettes.

| **Occupational Exposure/Agent** | **Associated Cancer** |
| :--- | :--- |
| Coal tar, certain oils, dyes | Skin cancer, Carcinoma scrotum |
| Asbestos | Lung cancer, Mesothelioma of pleura/peritoneum |
| Benzene (Benzol) | Leukemia |
| Aniline dyes, Benzidine, Magenta | Bladder cancer |
| Nickel, Chromium, Arsenic | Lung cancer, Nasal sinus cancer |
| Vinyl chloride | Liver cancer |

### **5. Biological Agents (Viruses, Bacteria & Parasites)**
Chronic infections contribute to approximately 18% of the global cancer burden, with a substantially larger fraction in low-income countries.

| **Biological Agent** | **Associated Cancer** |
| :--- | :--- |
| Hepatitis B (HBV) and Hepatitis C (HCV) | Hepatocellular carcinoma (Liver cancer) |
| Human Papillomavirus (HPV) | Cervical cancer, Ano-genital cancers |
| Epstein-Barr Virus (EBV) | Burkitt's lymphoma, Nasopharyngeal carcinoma |
| Human T-cell leukemia virus (HTLV-1) | Adult T-cell leukemia/lymphoma |
| Human Immunodeficiency Virus (HIV) | Kaposi's sarcoma, Non-Hodgkin's lymphoma |
| *Helicobacter pylori* (Bacteria) | Stomach cancer |
| *Schistosoma haematobium* (Parasite) | Carcinoma of the bladder |

### **6. Customs, Habits, and Lifestyles**
Cultural patterns and personal habits significantly influence local cancer incidence:
*   **Tobacco and betel chewing (Pan/Khaini):** Deeply linked to the extraordinarily high rates of oral cancer in the Indian subcontinent.
*   **Reverse smoking (*Chutta*):** The habit of smoking a cigar with the burning end *inside* the mouth leads to epidermoid carcinoma of the hard palate (Chutta cancer), commonly seen in Andhra Pradesh.
*   **Kangri use:** The custom of carrying a pot of burning coals (*Kangri*) close to the abdomen to keep warm in Kashmir leads to Kangri cancer (squamous cell carcinoma of the skin over the thigh and abdomen).

### **7. Physical & Chemical Agents (Radiation, Pollution, Toxins)**
*   **Sunlight (Ultraviolet radiation):** Continuous outdoor exposure is highly linked to skin cancers (squamous cell and basal cell carcinomas/rodent ulcers), especially in fair-skinned individuals.
*   **Ionizing Radiation (X-rays, gamma rays):** Increases the incidence of leukemia, thyroid cancer, and aplastic anemia.
*   **Air Pollution:** Particulate matter and polycyclic aromatic hydrocarbons (PAHs) are associated with an increased risk of lung cancer.
*   **Aflatoxin:** A highly carcinogenic metabolite produced by fungal contamination of food, strongly linked to liver cancer.

***

**Clinical Relevance:**
*   *Primary Prevention:* Because 80% to 90% of cancers are triggered by the environment, they are highly preventable through lifestyle counseling. Healthcare providers must actively promote **smoking cessation**, **alcohol moderation**, and adherence to a **prudent diet** (high-fiber, low-fat) to reduce population-level cancer morbidity.
*   *Immunization:* Administering vaccines against known oncogenic viruses—specifically the **Hepatitis B vaccine** (to prevent hepatocellular carcinoma) and the **HPV vaccine** (to prevent cervical cancer)—is a highly effective and necessary public health strategy.
*   *Occupational Health:* Implementation of pre-placement and periodic examinations, use of protective gear, adequate ventilation, and substituting hazardous chemicals in factories can drastically reduce the incidence of occupational cancers.

> [!warning] Diagram Alert
> A web of causation flowchart demonstrating how various environmental factors (Tobacco, Diet, Occupational Toxins, and Infections) converge to cause genetic mutations and cellular dysplasia, eventually resulting in malignant Cancer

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
