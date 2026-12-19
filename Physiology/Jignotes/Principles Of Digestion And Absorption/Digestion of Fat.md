---
status: pending
tags: []
subject: Physiology
topic: Principles Of Digestion And Absorption
up: 699
---

# Digestion of Fat

### Dietary Lipids Overview

The majority of dietary fats ingested by humans consist of [[Triglycerides]] (also known as neutral fats), which are composed of a [[glycerol]] backbone esterified to three long-chain [[fatty acids]]. The diet also contains minor, but physiologically significant, quantities of [[phospholipids]], [[cholesterol]], and `cholesterol esters. Because these [[lipids]] are largely insoluble in water, they undergo a specialized, multi-step process of chemical and mechanical digestion to allow their absorption across the aqueous environment of the gastrointestinal tract.

---

### Digestion in the Mouth and Stomach

While the bulk of lipid digestion occurs further down the gastrointestinal tract, the initial stages begin in the mouth and stomach. This phase is responsible for less than 10% of overall `fat digestion.

- **Oral Cavity:** `Lingual lipase is secreted by the `Ebner glands located on the dorsal surface of the tongue. It mixes with food during [[mastication]].
- **Stomach:** `Gastric lipase is secreted by the [[chief cells]] of the `gastric mucosa.

**Limitations of Gastric Digestion:**

1.  Both lingual and gastric lipases are active at the highly acidic pH of the stomach but possess limited capability; they primarily hydrolyze triglycerides into diglycerides and [[free fatty acids]].
2.  They cannot hydrolyze the 2-position of the triglyceride molecule.
3.  The highly acidic environment causes the released `free fatty acids` to remain protonated, rendering them largely insoluble and unavailable for immediate absorption.

---

### Emulsification of Fat

Before robust chemical digestion can occur, large fat globules must be broken down into tiny droplets. This process, known as emulsification, significantly increases the total surface area of the fat, providing maximum exposure for water-soluble `pancreatic enzymes.

- **Mechanical Agitation:** Begins in the stomach with `retropulsion and mixing movements, breaking fat into smaller droplets.
- **Chemical Emulsification:** Occurs predominantly in the [[Parts of GI System|duodenum]] under the influence of [[bile]].
- **Role of Bile:** [[Bile salts]] and `lecithin (a phospholipid) contained in bile act as biological detergents. These molecules are highly _amphipathic_—they have a hydrophilic (water-soluble) head and a hydrophobic (fat-soluble) tail. The hydrophobic tails dissolve into the fat droplet, while the hydrophilic heads project outward into the surrounding aqueous `chyme, preventing the droplets from coalescing back together.

> [!warning] Diagram Alert
> Flowchart demonstrating the physical breakdown of a large fat globule into small emulsified droplets surrounded by amphipathic bile salts and lecithin

---

### Digestion in the Small Intestine

The `small intestine is the critical site for lipid digestion, facilitated by potent enzymes secreted in the [[pancreatic juice]].

#### 1. Digestion of Triglycerides

- **Pancreatic lipase:** The single most important enzyme for triglyceride digestion. It attacks emulsified fat droplets and rapidly hydrolyzes the ester bonds at the 1- and 3-positions of the `triglycerides`.
- **End Products:** The reaction yields two molecules of `free fatty acids` and one molecule of `2-monoglycerides.
- **Role of Colipase:** [[Bile acids]] coat the fat droplet so thoroughly that they actually displace and inhibit pancreatic lipase. To counter this, the [[exocrine pancreas]] secretes a proenzyme that is activated by [[trypsin]] into `colipase`. Colipase acts as a crucial bridging molecule that binds to both the `bile salts`and the`pancreatic lipase`, firmly anchoring the enzyme to the fat droplet surface to sustain its lipolytic activity.

#### 2. Digestion of Cholesterol and Phospholipids

- **Cholesterol esterase:** This pancreatic enzyme hydrolyzes `cholesterol esters` to yield `free cholesterol and `free fatty acids`. It also catalyzes the breakdown of esters of fat-soluble vitamins.
- **[[Phospholipases|Phospholipase A2]]:** Secreted as a proenzyme and activated by trypsin, this enzyme cleaves fatty acids from `phospholipids` (like lecithin) to form `lysophospholipids and `free fatty acids`.

| Enzyme                   | Source                | Primary Substrate  | End Products                        |
| :----------------------- | :-------------------- | :----------------- | :---------------------------------- |
| **Lingual Lipase**       | Tongue (Ebner glands) | Triglycerides      | Diglycerides, Free fatty acids      |
| **Gastric Lipase**       | Stomach (Chief cells) | Triglycerides      | Diglycerides, Free fatty acids      |
| **Pancreatic Lipase**    | Exocrine Pancreas     | Triglycerides      | 2-Monoglycerides, Free fatty acids  |
| **Cholesterol Esterase** | Exocrine Pancreas     | Cholesterol esters | Free cholesterol, Free fatty acids  |
| **Phospholipase A2**     | Exocrine Pancreas     | Phospholipids      | Lysophospholipids, Free fatty acids |

---

### Micelle Formation and Transport

The final products of lipolysis (`free fatty acids`, `2-monoglycerides`, and `cholesterol`) are poorly soluble in the aqueous intestinal fluid. Without a transport mechanism, they would never reach the absorptive surface.

- **Formation of Micelles:** High concentrations of `bile salts` in the intestinal lumen spontaneously aggregate to form tiny, cylindrical structures known as `micelles`.
- **Structure:** The hydrophobic centers of the micelles dissolve the water-insoluble products of lipid digestion, while the hydrophilic exteriors keep the entire complex dissolved in the bulk aqueous solution.
- **Ferrying Mechanism:** Micelles act as transport vehicles (ferries). They penetrate the unstirred water layer that coats the intestinal mucosa and transport the lipid digestion products directly to the `brush border of the [[Absorption of Carbohydrates|enterocytes]].
- **Absorption:** At the cell membrane, the lipids diffuse out of the micelle and into the interior of the enterocyte. The empty `bile salts` are left behind in the lumen, where they move back into the `chyme` to ferry more lipids, before eventually being reabsorbed in the `terminal ileum (enterohepatic circulation).

> **Mnemonic for the Steps of Fat Digestion and Absorption:**
> **E**ven **F**at **P**eople **M**ust **A**bsorb
>
> - **E**mulsification (Bile salts + mechanical mixing)
> - **F**ragmentation / Hydrolysis (Pancreatic Lipase + Colipase)
> - **P**ackaging (Micelle formation)
> - **M**ovement (Transport across the unstirred water layer)
> - **A**bsorption (Diffusion into enterocytes)

> [!warning] Diagram Alert
> Cross-sectional diagram of a micelle showing the hydrophilic heads of bile salts facing outward and hydrophobic lipid digestion products trapped in the center, delivering contents to the enterocyte brush border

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
