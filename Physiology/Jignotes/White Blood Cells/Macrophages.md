---
status: pending
tags: []
subject: Physiology
topic: White Blood Cells
up: 484
---

# Macrophages

### Origin and Development

Macrophages are large, highly phagocytic cells derived from circulating [[monocytes]]. They form a critical component of the body's immune system and serve as the second line of defense against invading pathogens, particularly in chronic infections. 

The developmental sequence occurs primarily in the bone marrow and follows the myeloid lineage:
1. **Myeloid stem cells** differentiate into **monoblasts**.
2. Monoblasts mature into **promonocytes**.
3. Promonocytes develop into mature **monocytes**, which are released into the peripheral blood.
4. Monocytes circulate in the bloodstream for a short period (constituting 2–8% of total [[Functions of Blood|leukocytes]]) before undergoing diapedesis to emigrate into tissues. 
5. Once inside the tissues, they swell significantly in size, acquire abundant lysosomes, and transform into mature **[[tissue macrophages]]**.

> [!warning] Diagram Alert
> Flowchart showing the hematopoiesis pathway from pluripotent stem cell to myeloid stem cell, down to monoblast, promonocyte, circulating monocyte, and finally tissue macrophage

### Structure and Morphology

Mature macrophages possess distinct morphological characteristics adapted for their phagocytic and immune-regulatory roles:
* **Size:** They are the largest of the white blood cells, ranging from 25 to 50 μm in diameter.
* **Nucleus:** Typically single, eccentric, and reniform (kidney-shaped) or fusiform with one or two nucleoli. 
* **Cytoplasm:** Abundant and ground-glass in appearance, containing numerous large **azurophil granules**.
* **Organelles:** Highly enriched with **[[lysosomes]]** containing powerful hydrolytic enzymes (e.g., [[acid phosphatase]], lysozyme) and reactive oxygen species generators essential for microbial killing.
* **Surface Receptors:** Their cell membrane is studded with functional receptors, including:
  * **Fc receptors** for binding [[IgG]], [[IgA]], and [[IgE]] antibodies (aiding in opsonization).
  * **[[Complement receptors]]**.
  * Receptors for various [[Cytokines|cytokines]] and hormones.
  * **MHC class II** molecules, which are vital for antigen presentation.

### The Mononuclear Phagocyte System (MPS)

Formerly known as the reticuloendothelial system, the **[[mononuclear phagocyte system]]** is a highly distributed network composed of circulating monocytes, mobile macrophages, and fixed tissue macrophages. When monocytes enter specific organs, they differentiate into highly specialized fixed macrophages adapted to the local microenvironment.

| Tissue / Organ | Specialized Macrophage Name |
| :--- | :--- |
| Liver | [[Kupffer cells]] |
| Brain and Central Nervous System | Microglia |
| Lungs | Alveolar macrophages |
| Bone / Bone Marrow | [[Osteoclasts]] |
| Skin | [[Langerhans Cell Histiocytosis\|Langerhans cells]] / Histiocytes |
| Connective Tissue | Histiocytes |
| Kidney | Mesangial cells |
| Spleen and Lymph Nodes | Tissue macrophages (e.g., Red pulp macrophages) |
| Synovium | Type A synovial cells |

> **Mnemonic for MPS Locations:** 
> **M**acrophages **A**re **K**nown **T**o **O**bliterate **L**ocal **M**icrobes
> **M**icroglia (Brain)
> **A**lveolar (Lungs)
> **K**upffer (Liver)
> **T**issue macrophages (Spleen/Lymph)
> **O**steoclasts (Bone)
> **L**angerhans (Skin)
> **M**esangial (Kidney)

### Key Physiological Functions

#### 1. Powerful Phagocytosis
Macrophages are professional phagocytes. They are much more powerful than [[Leukocyte Classification#Neutrophils|neutrophils]] and are capable of engulfing whole bacteria, large parasites, and necrotic tissue debris (up to 5 times more bacteria than a neutrophil). 
* **Mechanism:** The macrophage extends pseudopods to engulf the target, forming a phagosome. This fuses with a lysosome to create a **phagolysosome**, where hydrolytic enzymes and highly reactive oxidants (like hydrogen peroxide and superoxide anions) digest the pathogen.

#### 2. Antigen Presentation
Macrophages serve as crucial **[[Antigen Presenting Cells|antigen-presenting cells]]** (APCs), bridging the innate and adaptive immune systems.
* After digesting a pathogen, the macrophage isolates specific peptide fragments (antigens).
* These antigens are complexed with **MHC class II** molecules and displayed on the macrophage's cell surface.
* This complex is recognized by the T cell receptor on **[[Helper T cells]]** (CD4+ cells), which then activate the broader adaptive immune response (both cellular and humoral immunity).

> [!warning] Diagram Alert
> Schematic showing a macrophage engulfing a bacterium, digesting it, and presenting a peptide fragment on an MHC Class II molecule to a CD4+ Helper T cell

#### 3. Secretion of Cytokines and Chemokines
When activated by tissue injury or infection, macrophages secrete a barrage of chemical mediators that orchestrate [[inflammation]] and [[fever]]:
* **Interleukin-1 (IL-1), Interleukin-6 (IL-6), and Tumor Necrosis Factor-alpha (TNF-α):** Pro-inflammatory cytokines that induce fever, activate endothelial cells, and stimulate the production of acute-phase proteins in the liver.
* **Granulocyte-Macrophage Colony-Stimulating Factor (GM-CSF):** Stimulates the bone marrow to produce more WBCs.

#### 4. Red Blood Cell Destruction and Iron Recycling
In the spleen, red pulp macrophages recognize and phagocytose senescent (old) or damaged [[Red Cells|erythrocytes]] (extravascular hemolysis). They break down [[hemoglobin]], recycle iron (storing it as [[Iron Storage|ferritin]] or releasing it to [[Iron\|transferrin]]), and convert heme into [[bilirubin]] for hepatic excretion.

### Clinical and Applied Physiology

* **Monocytosis:** An abnormal increase in peripheral blood monocytes. It is highly indicative of **chronic infections** (such as [[tuberculosis]], [[malaria]], [[cytomegalovirus]], and kala-azar), autoimmune diseases, and certain leukemias (e.g., chronic myelomonocytic leukemia).
* **Granuloma Formation:** In chronic inflammatory states (like tuberculosis), macrophages undergo morphological changes to become **epithelioid cells**. Multiple macrophages can also fuse together to form large **multinucleate giant cells** that wall off indigestible foreign bodies or persistent pathogens, creating a granuloma.
* **Lysosomal Storage Diseases:** Genetic enzyme deficiencies within the macrophage lysosomes lead to the accumulation of toxic metabolites. Classic examples include **[[Gaucher disease]]** (deficiency of acid β-glucosidase leading to hepatosplenomegaly) and **[[Niemann-Pick disease]]** (sphingomyelinase deficiency).
* **Chediak-Higashi Syndrome:** A genetic mutation resulting in defective lysosomal transport proteins, which impairs [[Phagocytosis|phagocytosis]] and leaves patients highly susceptible to recurrent bacterial infections.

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
