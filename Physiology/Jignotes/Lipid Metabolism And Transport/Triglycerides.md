---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 725
---

# Triglycerides

### Structure and Chemistry
Triglycerides (also known as [[triacylglycerols]] or neutral fat) are the predominant form of lipid in the human diet and the primary storage form of energy in the body. 
*   **Chemical Composition:** They are composed of a single [[glycerol]] backbone esterified to three [[fatty acids]].
*   **Fatty Acid Chains:** The majority of dietary triglycerides contain long-chain fatty acids (carbon chains > 12 carbons). These fatty acids can be saturated or unsaturated.
*   **Hydrophobicity:** Because they are highly hydrophobic, they cannot dissolve in aqueous solutions like [[Blood|blood plasma]] and require specialized mechanisms for transport and digestion.

### Digestion and Absorption
The breakdown of dietary triglycerides occurs predominantly in the small intestine through a coordinated enzymatic process.
*   **Emulsification:** Large lipid droplets are emulsified by [[bile acids]] secreted by the liver and stored in the gallbladder. This increases the surface area for enzymatic action.
*   **Enzymatic Hydrolysis:** Pancreatic lipase is the primary enzyme responsible for digestion. It specifically hydrolyzes the ester bonds at the 1 and 2 positions of the triglyceride molecule.
*   **Products:** The breakdown yields two [[free fatty acids]] and one monoglyceride.
*   **Cofactor Requirement:** Bile acids normally displace lipase from the lipid droplet. However, colipase (a protein cofactor in pancreatic juice) acts as a bridging molecule that binds to both bile acids and pancreatic lipase, firmly anchoring the enzyme to the oil droplet.

> [!warning] Diagram Alert
> flowchart showing the digestion of triglycerides in the small intestine by pancreatic lipase and subsequent packaging into chylomicrons

### Transport in the Circulation
Because triglycerides are insoluble in water, they are transported through the bloodstream packaged within complex lipid-protein spherical structures called [[lipoproteins]]. There are two major triglyceride-rich lipoproteins:

| Lipoprotein Type | Source | Primary Cargo | Function |
| :--- | :--- | :--- | :--- |
| **[[Chylomicrons]]** | Enterocytes (Intestine) | Exogenous (dietary) triglycerides (~85% of particle) | Deliver dietary fat to skeletal muscle, [[cardiac muscle]], and adipose tissue. |
| **Very-low-density lipoproteins ([[Very low density Lipoprotein\|VLDL]])** | Hepatocytes (Liver) | Endogenous (hepatic) triglycerides | Transport newly synthesized lipids from the liver to peripheral tissues. |

*   **Extraction by Tissues:** The enzyme [[lipoprotein lipase]] (LPL), located on the endothelial surface of capillaries (especially in adipose tissue and skeletal muscle), digests the triglycerides within these circulating lipoproteins, allowing the tissues to absorb the resulting free fatty acids for energy use or storage.

> **Mnemonic for Triglyceride Transport:**
> **C**hylomicrons **C**arry **T**riglycerides from the **D**iet.
> **V**LDL **V**ehicles **L**iver's **T**riglycerides.

### Cellular Metabolism of Triglycerides

#### Anabolism (Storage phase / Digestive phase)
During the fed state, excess calories are stored as triglycerides primarily in adipocytes (white fat), which contain a single large lipid droplet. 
*   **Role of Insulin:** [[Insulin]] is the major anabolic hormone. It promotes the storage of triglycerides by:
    1.  Stimulating the synthesis and activity of lipoprotein lipase in adipose tissue to extract fatty acids from the blood.
    2.  Promoting [[glucose]] entry into cells, which is converted to glycerol-3-phosphate (the backbone needed for esterification).
    3.  Inhibiting [[hormone-sensitive lipase]], thus preventing fat breakdown.
*   **Hepatic Synthesis:** In the liver, excess glucose undergoes de novo lipogenesis to form free fatty acids. These are esterified to glycerol-3-phosphate to form triglycerides, which are then packaged into VLDL for export.

#### Catabolism (Fasting phase / Lipolysis)
During fasting, stress, or intense exercise, the body relies on stored triglycerides for energy.
*   **Enzymatic Breakdown:** The enzyme hormone-sensitive lipase (HSL) within adipocytes hydrolyzes stored triglycerides into free fatty acids and glycerol.
*   **Utilization:** The free fatty acids bind to [[Albumin|serum albumin]] in the blood and are transported to the liver and muscles for [[beta-oxidation]] and [[ketogenesis]]. The glycerol is transported to the liver for [[gluconeogenesis]].

**Hormonal Regulation of Triglyceride Metabolism**

| Hormone | Metabolic State | Action on Triglycerides | Key Target Enzyme |
| :--- | :--- | :--- | :--- |
| **Insulin** | Fed / Digestive | Promotes storage (Lipogenesis) | Activates lipoprotein lipase; Inhibits hormone-sensitive lipase |
| **[[Glucagon]]** | Fasting | Promotes breakdown (Lipolysis) | Activates hormone-sensitive lipase |
| **[[Epinephrine]] / [[Norepinephrine]]** | Stress / Exercise | Promotes rapid breakdown (Lipolysis) | Activates hormone-sensitive lipase via [[Adenylyl Cyclase-cAMP System\|cAMP]] |

### Clinical Significance
*   **Hepatic Steatosis (Fatty Liver):** An excessive accumulation of intrahepatic triglycerides can occur due to high dietary intake or altered metabolism. This accumulation is strongly linked to the development of [[Metabolic Syndrome|insulin resistance]] and metabolic syndrome.
*   **[[Hypertriglyceridemia]]:** Elevated levels of circulating triglycerides (carried in VLDL and chylomicrons) are an independent risk factor for [[Cardiovascular Diseases|cardiovascular disease]] and [[atherosclerosis]]. Extremely high levels can precipitate episodes of [[acute pancreatitis]].
*   **[[Diabetic Ketoacidosis]]:** In the absence of insulin (such as in unmanaged Type 1 Diabetes), uninhibited hormone-sensitive lipase causes massive release of free fatty acids. The liver rapidly converts these into [[ketone bodies]], leading to a dangerous drop in blood pH.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
