---
status: pending
tags: []
subject: Physiology
topic: Gastric Secretion
up: 623
---

# Functions of Stomach

### Major Functions of the Stomach

The stomach is a critical, multi-functional organ of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] that bridges the esophagus and the [[Parts of GI System|duodenum]]. While it is primarily known for its role in digestion, its functions broadly categorize into mechanical, secretory, protective, and absorptive domains. 

#### 1. Mechanical Functions (Motor Functions)
The motor patterns of the stomach are functionally divided between its proximal and distal regions:
*   **Storage (Reservoir Function):** The proximal stomach (comprising the cardia, fundus, and upper body of stomach) undergoes receptive relaxation and adaptive relaxation. This allows the stomach to store large quantities of food (up to 1.5 to 2 liters in adults) without a significant increase in intragastric pressure. 
*   **Mixing and Grinding:** The distal stomach (comprising the lower body and gastric antrum) exhibits powerful phasic contractions. These peristaltic waves physically break down food particles and mix them thoroughly with gastric juice to form a semi-liquid mixture called chyme.
*   **Controlled Emptying:** The pylorus (or pyloric sphincter) regulates the delivery of chyme into the duodenum. Emptying occurs at a slow, controlled rate, ensuring that the small intestine has adequate time for neutralization of acid, optimal digestion, and absorption of nutrients.

> [!warning] Diagram Alert
> anatomy and functional regions of the stomach highlighting the proximal reservoir region and distal grinding region

#### 2. Secretory Functions and Chemical Digestion
The gastric mucosa contains deep tubular glands (such as the [[oxyntic glands]] and [[pyloric glands]]) that produce a voluminous amount of gastric juice (1 to 2.5 liters per day). This secretion initiates chemical digestion and facilitates specific vitamin absorption.

| Secretory Cell | Location | Secretion | Primary Function |
| :--- | :--- | :--- | :--- |
| **[[Parietal cells]]** (Oxyntic cells) | Body & Fundus | **Hydrochloric acid (HCl)** | Lowers pH (0.7–4.0) to activate pepsinogen, denature proteins, and kill ingested microbes. |
| **Parietal cells** | Body & Fundus | **[[Vitamin B12\|Intrinsic factor]] (IF)** | Essential glycoprotein required for the absorption of [[Vitamin B12]] (cobalamin) in the terminal ileum. |
| **[[Chief cells]]** (Peptic cells) | Body (Base of glands) | **Pepsinogen** | Inactive zymogen that converts to the active protease **[[pepsin]]** at low pH; initiates protein digestion. |
| **Chief cells** | Body | **Gastric lipase** | Initiates the digestion of dietary triglycerides (fats). |
| **Mucous neck cells** & **Surface mucous cells** | Entire Gastric Mucosa | **Mucus** & **[[Bicarbonate Buffer\|Bicarbonate]]** | Forms a protective gel layer (the gastric mucosal barrier) that prevents autodigestion of the epithelium by acid and pepsin. |
| **G cells** | Antrum & Pylorus | **[[Gastrin]]** | Endocrine hormone that stimulates parietal cells to secrete HCl and exerts a trophic (growth) effect on the gastric mucosa. |
| **ECL cells** (Enterochromaffin-like cells) | Body | **[[Histamine]]** | Paracrine mediator that strongly stimulates HCl secretion by binding to H2 receptors on parietal cells. |
| **D cells** | Antrum | **[[Somatostatin]]** | Paracrine hormone that inhibits gastrin release and directly inhibits acid secretion (negative feedback mechanism). |

> **Mnemonic for Gastric Cells & Secretions:**
> **"G**o **P**lay **C**hess **M**y **E**xcellent **S**tudent"
> *   **G** cells ➔ **G**astrin
> *   **P**arietal cells ➔ **P**rotons (HCl) & **P**rotein (Intrinsic Factor)
> *   **C**hief cells ➔ **C**hops proteins (Pepsinogen)
> *   **M**ucous cells ➔ **M**ucus
> *   **E**CL cells ➔ **H**istamine (E sounds like H)
> *   **S**omatostatin ➔ from D cells (Stops secretion)

#### 3. Protective and Defensive Functions
The stomach serves as an essential frontline defender for the immune system and gastrointestinal tract:
*   **Sterilization of the Meal:** The extreme acidity provided by Hydrochloric acid acts as a potent bactericidal agent, destroying most ingested bacteria and pathogens.
*   **Gastric Mucosal Barrier:** The thick, insoluble mucus and locally trapped bicarbonate ions buffer the acid at the mucosal surface, preventing mechanical injury and chemical autodigestion. Disruption of this barrier by [[Helicobacter pylori]] or NSAIDs leads to [[gastritis]] or [[peptic ulcer disease]].
*   **Vomiting Reflex:** Through excessive irritation, overdistention, or exposure to noxious toxins, the stomach can abruptly rid itself of its contents via emesis to protect the lower gastrointestinal tract.

#### 4. Absorptive Functions
While the stomach is *not* a primary absorptive organ (most nutrient absorption occurs in the small intestine), its highly vascularized mucosal lining does permit the rapid absorption of certain highly lipid-soluble substances, including:
*   **Alcohol** (ethanol)
*   Some weak acids, most notably **[[Aspirin#Aspirin|Aspirin]]** and other **NSAIDs**
*   Trace amounts of water and simple salts.

#### 5. Erythropoietic Function (Indirect)
Through the secretion of Intrinsic factor, the stomach plays a mandatory role in [[erythropoiesis]] (red blood cell production). Lack of Intrinsic factor—whether due to autoimmune destruction of parietal cells or [[gastrectomy]]—results in the failure to absorb Vitamin B12, leading to a severe condition known as **[[pernicious anemia]]** (a type of [[megaloblastic anemia]]) and subsequent neurological degeneration.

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
