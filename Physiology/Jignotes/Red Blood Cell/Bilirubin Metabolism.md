---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 427
---

# Bilirubin Metabolism

### Breakdown of Red Blood Cells

[[Red Cells|Red blood cells]] (RBCs) have a normal life span of approximately 120 days. At the end of their life cycle, senescent red blood cells are picked up and phagocytosed by[[macrophages]] of the reticuloendothelial system in a process known as extravascular destruction.

- Upon destruction, [[hemoglobin]] is released and broken down into its constituent components: [[heme]] and globin.
- The globin chains are further degraded into reusable [[amino acids]].
- The heme portion undergoes a two-stage enzymatic degradation to form bile pigments.

> [!warning] Diagram Alert
> Flowchart showing the sequential breakdown of hemoglobin into heme and globin, followed by the enzymatic conversion of heme to biliverdin and then to bilirubin inside a macrophage

### Stages of Bilirubin Metabolism

#### 1. Macrophage Phase (Formation of Bilirubin)

The initial formation of [[bilirubin]] takes place within the phagocytic cells of the reticuloendothelial system (such as Kupffer cells in the liver and cells in the spleen).

- **Action of Heme Oxygenase:** The enzyme heme oxygenase cleaves the heme ring. This reaction liberates [[iron]] (Fe³⁺) and [[carbon monoxide]] (CO), yielding a green pigment known as biliverdin.
- **Action of Biliverdin Reductase:** Biliverdin is immediately reduced by the enzyme biliverdin reductase into the yellow pigment [[Bilirubin Metabolism|unconjugated bilirubin]].

#### 2. Transport in the Blood

- Because unconjugated bilirubin is highly lipid-soluble and essentially insoluble in aqueous solutions at neutral pH, it cannot travel freely in the blood.
- To safely reach the liver, it binds tightly to [[Albumin|plasma albumin]] to form an albumin-bilirubin complex.

#### 3. Hepatic Phase (Uptake, Conjugation, and Excretion)

Once the albumin-bilirubin complex reaches the liver, it undergoes three crucial steps within the hepatocytes:

1.  **Uptake:** The complex enters the space of Disse, where unconjugated bilirubin dissociates from albumin. It is selectively taken up across the basolateral membrane of the hepatocyte via an organic anion transporting polypeptide (OATP) transporter and bound to cytoplasmic proteins.
2.  **Conjugation:** Inside the hepatocyte, the bilirubin is delivered to the [[Cytoplasm and its organelles\|smooth endoplasmic reticulum]]. Here, the enzyme UDP-glucuronosyltransferase (UGT) catalyzes the conjugation of bilirubin with one or two molecules of [[glucuronic acid]]. This forms bilirubin diglucuronide (and monoglucuronide), making the molecule highly water-soluble.
3.  **Excretion:** The water-soluble [[Conjugated Billirubin]] is actively transported against a concentration gradient across the canalicular membrane into the `bile canaliculi. This step is mediated by the multidrug resistance protein-2 (MRP-2).

#### 4. Intestinal Phase and Final Fate

- The conjugated bilirubin flows through the biliary tract and empties into the intestine. Because of its conjugated state, it cannot be absorbed across the intestinal wall.
- Inside the intestine, it is processed into stercobilinogen and excreted in the feces. This conversion is largely responsible for the typical dark color of stool.
- A fraction of the bilirubin products (roughly 20%) enters the kidneys and is excreted as urobilinogen in the urine.

---

### Key Differences in Bilirubin Types

| Feature             | Unconjugated Bilirubin (Indirect) | Conjugated Bilirubin (Direct)                   |
| :------------------ | :---------------------------------- | :------------------------------------------------ |
| **Solubility**      | Lipid-soluble (Hydrophobic)         | Water-soluble (Hydrophilic)                       |
| **Blood Transport** | Tightly bound to albumin          | Free or loosely bound in plasma                   |
| **Urine Excretion** | Absent (cannot cross glomerulus)    | Present (can be excreted in urine if levels rise) |
| **Formation Site**  | Macrophages of RES                | Hepatocytes (smooth endoplasmic reticulum)    |

---

### Clinical Correlates & Pathophysiology

Defects in any stage of bilirubin metabolism can lead to the accumulation of bilirubin in the blood ([[Hereditary Hyperbillirubinemia|hyperbilirubinemia]]), producing the clinical sign of [[jaundice]] (yellowing of the skin and conjunctiva).

- **[[Pre-Hepatic Jaundice|Hemolytic Jaundice]] (Prehepatic):** Caused by an excess of hemolysis (RBC destruction) that overwhelms the liver's conjugating capacity, resulting in the accumulation of unconjugated bilirubin.
- **[[Hepatic Jaundice]]:** Caused by liver disease or defects in the conjugation process, leading to a build-up of both unconjugated and conjugated bilirubin.
  - _Special Case:_ [[Crigler-Najjar syndrome]] is a congenital condition caused by a missense mutation that results in the partial or complete lack of the UDP-glucuronosyltransferase(UGT) enzyme. This causes severe accumulation of unconjugated bilirubin, carrying a high risk of neurological injury. Blue light therapy can be used to convert the bilirubin into more water-soluble forms that can be excreted in the urine.
- **[[Post-Hepatic Jaundice|Obstructive Jaundice]] (Posthepatic):** Caused by a blockage to the flow of bile (e.g., gallstones). This results in the accumulation of conjugated bilirubin that regurgitates into the blood.

---

### Mnemonic for Bilirubin Pathway

**H**appy **M**acrophages **B**reak **H**emoglobin **B**efore **L**iver **C**onjugates **I**nto **S**tool.

- **H**emoglobin
- **M**acrophages
- **B**iliverdin
- **H**eme Oxygenase
- **B**ilirubin (Unconjugated)
- **L**iver (OATP transport)
- **C**onjugation (UGT enzyme)
- **I**ntestine
- **S**tercobilinogen/Stercobilin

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
