---
status: pending
tags: []
subject: Physiology
topic: Secretion Of Saliva
up: 620
---

# Functions of Saliva

Saliva is a complex, slightly hypotonic, and alkaline fluid secreted by the [[salivary glands]] (parotid, submandibular, sublingual, and minor glands). It plays a multitude of vital roles in digestion, oral hygiene, and overall systemic homeostasis. 

#### **1. Mechanical & Physical Functions**
*   **Lubrication and Bolus Formation:** The mucin (glycoprotein) content of saliva coats the chewed food, lubricating it and binding it into a cohesive food bolus. This facilitates smooth and safe swallowing ([[deglutition]]) without damaging the esophageal mucosa.
*   **Facilitation of Speech:** Saliva keeps the oral mucosa, lips, and tongue moist. A dry mouth ([[xerostomia]]) severely impairs articulation and speech.
*   **Solvent for Taste:** Saliva dissolves dry food particles, allowing sapid molecules to reach and stimulate the [[taste buds]] (gustation).
*   **Dilution and Cooling:** It dilutes hot or highly irritating substances (e.g., spicy foods), protecting the delicate buccal mucosa from thermal or chemical injury.

#### **2. Digestive Functions**
Saliva initiates the chemical breakdown of macronutrients in the oral cavity.
*   **Carbohydrate Digestion:** Contains salivary amylase (also known as ptyalin), a serous secretion that begins the hydrolysis of starches (α-1,4-glycosidic linkages) into maltose, maltotriose, and α-limit dextrins. 
*   **Lipid Digestion:** Contains lingual lipase (secreted by minor salivary glands), which initiates the digestion of dietary [[triglycerides]] into fatty acids and diglycerides.

#### **3. Protective & Hygienic Functions**
Saliva acts as the primary defense mechanism of the [[oral cavity]].
*   **Oral Clearance:** The continuous flow of saliva actively washes away food debris and unattached pathogenic bacteria, depriving microbes of metabolic support.
*   **Antimicrobial Action:**
    *   **Lysozyme:** An enzyme that directly attacks and lyses bacterial cell walls (bactericidal).
    *   **Lactoferrin:** Binds free iron in the saliva, depriving bacteria of this essential nutrient (bacteriostatic).
    *   **Thiocyanate ions:** Enter bacteria (aided by lysozyme) and become highly bactericidal.
    *   **Secretory IgA:** Provides local mucosal immunity by neutralizing viruses and preventing bacterial adherence to the dental enamel and mucosa.
*   **Buffering Action:** Rich in bicarbonate ions, saliva maintains an oral pH of ~7.0. This neutralizes acid produced by oral bacteria and any refluxed gastric acid, actively preventing tooth decay (dental caries) and esophageal erosions.
*   **Enamel Protection:** Proline-rich proteins in saliva protect the dental enamel and bind to toxic tannins, reducing their toxicity.

#### **4. Systemic & Other Functions**
*   **Excretory Function:** Saliva serves as a minor route for the excretion of certain heavy metals, thiocyanate, and pharmacological agents like [[morphine]].
*   **Temperature Regulation:** In certain mammals (e.g., dogs), copious salivation and panting serve as a major mechanism for heat dissipation and body temperature regulation.
*   **Water Balance:** Reduced salivary flow during dehydration causes a drying of the oral mucosa, which acts as a potent stimulus for the [[thirst center]] in the Adrenal Gland to encourage water intake.

---

### **Summary Table: Major Salivary Constituents and Their Roles**

| Constituent | Source/Nature | Primary Physiological Function |
| :--- | :--- | :--- |
| **Mucin** | Glycoprotein | Lubrication, food bolus formation, swallowing |
| **Ptyalin** | Salivary amylase | Hydrolysis of dietary starches |
| **Lingual Lipase** | Enzyme | Digestion of dietary fats |
| **Bicarbonate ions** | Electrolyte buffer | Neutralizes acids, prevents dental caries |
| **Lysozyme** | Enzyme | Bactericidal; destroys bacterial cell walls |
| **Lactoferrin** | Protein | Bacteriostatic; chelates iron |
| **Secretory IgA** | Antibody | Local mucosal immunity |

---

> [!warning] Diagram Alert
> A comprehensive flowchart illustrating the multi-system functions of saliva, categorized into Mechanical, Digestive, Protective, and Excretory branches

### **Mnemonic**
To remember the broad functions of saliva, remember: **S**aliva **P**rotects **E**very **D**og's **T**ongue, **L**ips, & **T**eeth!
*   **S** – **S**peech facilitation
*   **P** – **P**rotection (antibacterial, immunological, buffering)
*   **E** – **E**xcretion (heavy metals, drugs)
*   **D** – **D**igestion (amylase, lipase)
*   **T** – **T**emperature regulation (panting)
*   **L** – **L**ubrication (swallowing, mucin)
*   **T** – **T**aste (solvent function)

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
