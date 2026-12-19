---
status: pending
tags: []
subject: Physiology
topic: Metabolism By Liver
up: 749
---

# Bilirubin Metabolism 1

### Overview of Bilirubin Metabolism

[[Bilirubin]] is the primary degradation product of [[hemoglobin]] from senescent or damaged red blood cells. Its metabolism is a multi-step process involving the reticuloendothelial system, transport in the bloodstream, processing by the liver, and eventual excretion via the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and kidneys.

> [!warning] Diagram Alert
> Flowchart of Bilirubin Metabolism from Heme degradation in Macrophages to Hepatic Conjugation and Intestinal Excretion

### 1. Extrahepatic Phase: Formation of Bilirubin
The destruction of old red blood cells occurs extravascularly, primarily in the [[macrophages]] of the [[spleen]], bone marrow, and the [[Kupffer cells]] of the liver. 
*   **Hemoglobin Breakdown:** Hemoglobin is cleaved into [[heme]] and globin. The globin chains are broken down into [[amino acids]] for reuse.
*   **Heme Cleavage:** Heme is acted upon by the enzyme heme oxygenase. This reaction requires oxygen and [[NADPH]], liberating [[iron]] (reused for [[erythropoiesis]]) and [[carbon monoxide]] (exhaled), and producing a green pigment called biliverdin.
*   **Reduction to Bilirubin:** Biliverdin is rapidly reduced by the cytosolic enzyme biliverdin reductase to form the yellow pigment [[Bilirubin Metabolism|unconjugated bilirubin]] (also called indirect bilirubin). 

### 2. Transport in the Bloodstream
Because unconjugated bilirubin is highly lipophilic and essentially insoluble in aqueous solutions at a neutral pH, it must be bound to a carrier protein to circulate in the plasma.
*   **Albumin Binding:** Unconjugated bilirubin tightly, but reversibly, binds to [[albumin]]. This albumin-bilirubin complex prevents the lipophilic bilirubin from crossing the Blood-Brain Barrier and causing central nervous system toxicity.

### 3. Hepatic Phase
The hepatic handling of bilirubin involves three distinct stages: **Uptake, Conjugation, and Excretion** (Remember the mnemonic **U-C-E**).

*   **Uptake:** The albumin-bilirubin complex travels to the liver and enters the space of Disse. Bilirubin dissociates from albumin and is selectively transported across the basolateral membrane of the hepatocyte via the organic anion transporting polypeptide (OATP). Once inside, it binds to specific cytoplasmic proteins to prevent efflux back into the blood.
*   **Conjugation:** In the [[Cytoplasm and its organelles\|smooth endoplasmic reticulum]], unconjugated bilirubin is converted into a water-soluble form. The enzyme UDP-glucuronosyltransferase (UGT) catalyzes the transfer of one or two molecules of [[glucuronic acid]] (from uridine diphosphoglucuronic acid or UDPGA) to bilirubin, forming bilirubin monoglucuronide and bilirubin diglucuronide (collectively known as [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] or direct bilirubin).
*   **Excretion:** The highly water-soluble conjugated bilirubin is actively transported across the canalicular membrane into the bile canaliculi. This rate-limiting step is mediated by an ATP-dependent pump known as multidrug resistance-associated protein 2 (MRP2).

> *Mnemonic for Hepatic Phase:* **U**ncle **C**harlie's **E**ngine
> *   **U**ptake (via OATP)
> *   **C**onjugation (via UGT)
> *   **E**xcretion (via MRP2)

### 4. Intestinal Phase and Elimination
Once secreted into the biliary tree, conjugated bilirubin travels through the common bile duct into the [[Parts of GI System|duodenum]]. 
*   **Bacterial Conversion:** Conjugated bilirubin cannot be directly reabsorbed by the intestinal mucosa. In the terminal ileum and colon, bacterial enzymes deconjugate and reduce it to colorless tetrapyrrole compounds called urobilinogen and stercobilinogen.
*   **Fecal Excretion:** Most of the stercobilinogen remains in the colon, where it is oxidized to stercobilin, the brown pigment that gives feces their characteristic color.
*   **Enterohepatic Circulation & Renal Excretion:** Approximately 20% of the urobilinogen is reabsorbed into the portal circulation ([[enterohepatic circulation]]). Most is extracted by the liver and re-excreted into [[bile]], but a small fraction bypasses the liver, enters the systemic circulation, and is excreted by the kidneys. In the urine, it is oxidized to urobilin, giving urine its yellow color.

### Key Differences in Bilirubin Types

| Feature | Unconjugated Bilirubin (Indirect) | Conjugated Bilirubin (Direct) |
| :--- | :--- | :--- |
| **Water Solubility** | Insoluble (Lipophilic) | Soluble (Hydrophilic) |
| **Blood Transport** | Bound tightly to albumin | Free or loosely bound |
| **Urine Presence** | Absent (cannot be filtered by glomerulus) | Present (if elevated in [[blood]]) |
| **Brain Toxicity** | High (can cause [[Pre-Hepatic Jaundice\|kernicterus]]) | None |
| **Enzyme associated** | Heme oxygenase / Biliverdin reductase | UDP-glucuronosyltransferase |

### Clinical Correlates & Pathophysiology

*   **[[Jaundice]] (Icterus):** Yellowing of the skin, [[sclera]], and mucous membranes due to tissue deposition of bilirubin when plasma levels are elevated.
    *   *Prehepatic (Hemolytic) Jaundice:* Excessive hemolysis overwhelms the liver's conjugation capacity, leading to elevated unconjugated bilirubin and increased fecal stercobilinogen (dark stools).
    *   *Hepatic Jaundice:* Hepatocellular damage impairs uptake, conjugation, and excretion, elevating both unconjugated bilirubin and conjugated bilirubin.
    *   *Posthepatic (Obstructive) Jaundice:* Obstruction of bile flow (e.g., gallstones) causes regurgitation of conjugated bilirubin into the blood. Stools become pale (acholic), and urine becomes dark (due to renal excretion of water-soluble conjugated bilirubin).
*   **[[Crigler-Najjar Syndrome]]:** A congenital disorder affecting the UGT enzyme. 
    *   *Type I:* Complete absence of UGT, leading to severe, life-threatening unconjugated hyperbilirubinemia.
    *   *Type II:* Partial deficiency (about 10% of normal UGT activity), leading to milder symptoms. It can sometimes be managed with blue light therapy (phototherapy), which converts unconjugated bilirubin to a more water-soluble photoisomer that can be excreted in the urine without needing conjugation.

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
