---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Parasitic Diseases
up: 267
---
# Stool Concentration Techniques

### Overview of Stool Concentration Techniques

When the output of parasites is low in a fecal sample, direct microscopic examination may fail to detect them. In such cases, stool concentration techniques are employed to increase the yield of parasitic structures. 

**Key Indications:**
*   To detect low burdens of protozoan cysts, helminthic eggs, and parasitic larvae.
*   To conduct epidemiological analysis and population screening.
*   To assess the clinical response to antiparasitic treatment.

*Important Note:* While these methods successfully recover cysts, eggs, and larvae, the fragile trophozoites are typically destroyed during the concentration procedures. 

Broadly, these techniques are classified into two main categories:
1.  **Sedimentation techniques**
2.  **Flotation techniques**

---

### 1. Sedimentation Techniques

**Principle:** 
Parasitic elements have a higher specific gravity than the suspending fluid. Upon centrifugation, the heavier parasitic eggs, cysts, and larvae settle at the bottom of the tube to form a sediment.

#### Formol-Ether Sedimentation Technique
This is the most widely used sedimentation method in clinical laboratories. 

**Procedure:**
1.  Emulsify approximately half a teaspoon of feces in 10 mL of normal saline.
2.  Filter the fecal emulsion through two layers of woven gauze into a centrifuge tube and collect about 10 mL of the filtrate (use 3–4 mL if starting with a formalin-preserved stool).
3.  Fill the tube almost to the top with 0.85% saline (or 5–10% formalin) and centrifuge for 10 minutes at 500 × g.
4.  Discard the supernatant. Resuspend 0.5–1 mL of the remaining sediment in saline or formalin, fill to the top, and centrifuge again for 10 minutes at 500 × g.
5.  Resuspend the sediment in 5–10% formalin until the tube is half full and centrifuge. *(Note: This step can be skipped if the supernatant fluid was already clear after the first wash)*.
6.  Add 4–5 mL of General Anaesthetics (or ethyl acetate), seal the tube with a stopper, and shake vigorously to mix. Remove the stopper and centrifuge at 500 × g for 10 minutes.
7.  After centrifugation, four distinct layers will form:
    *   **Top layer:** Ether
    *   **Second layer:** A plug of fecal debris
    *   **Third layer:** A clear layer of formalin
    *   **Fourth layer (bottom):** The sediment containing the concentrated parasites.
8.  Dislodge the plug of debris from the sides of the tube using a glass rod and carefully discard the entire supernatant.
9.  Use a pipette to extract the sediment, prepare a saline mount or iodine mount, and examine it under a microscope.

> [!warning] Diagram Alert
> Schematic diagram of a centrifuge tube showing the four distinct layers formed in the formol-ether sedimentation technique (from top to bottom: ether, debris plug, formalin, and sediment)

**Modifications & Safety:**
Because ether is highly explosive, it is frequently replaced with safer alternatives like ethyl acetate, acetone, or the clearing agent Hemo-De, which provide equal efficacy.

**Advantages:**
*   Increases the sensitivity of detecting ova and cysts by 8–10 folds.
*   Maintains the original size and morphological shape of the parasitic structures.
*   Inexpensive, easy to perform, and effectively removes foul fecal odor.
*   The use of formalin kills the fecal parasites, eliminating the risk of acquiring a laboratory-acquired infection.

**Disadvantages:**
*   Live trophozoite forms are killed and cannot be detected.

---

### 2. Flotation Techniques

**Principle:**
The stool specimen is suspended in a specialized medium that possesses a greater density (higher specific gravity) than the helminthic eggs and protozoan cysts. Due to the density gradient, the lighter cysts and eggs float to the top meniscus of the fluid, where they can be collected by gently placing a glass slide on the surface.

**Common Flotation Methods:**
*   **Saturated salt flotation technique**
*   **Zinc sulfate flotation technique** (For formalin-preserved stools, a zinc sulfate solution with a specific gravity of 1.20 must be used).
*   **Sheather’s sugar flotation technique** (Widely used specifically for the concentration of coccidian parasites).

> [!warning] Diagram Alert
> Schematic diagram of the zinc sulfate flotation concentration technique showing parasitic cysts floating at the top meniscus of the test tube

**Performance Characteristics & Limitations:**
While highly effective for lighter structures, flotation techniques have limitations based on the weight and structure of the parasite eggs. 

*   **Surface Film:** Concentrates lighter protozoan cysts and specific nematode eggs.
*   **Bottom Deposit:** Heavy eggs, operculated eggs (like those of trematodes), and parasitic larvae are too dense to float and will deposit at the bottom of the tube.

#### What Floats and What Doesn't?

| Floats in Saturated Salt Solution | Does NOT Float in Saturated Salt Solution |
| :--- | :--- |
| Fertilized eggs of *[[Ascaris lumbricoides]]* | Unfertilized eggs of *Ascaris lumbricoides* |
| Eggs of *[[Trichuris trichiura]]* | Operculated eggs (e.g., *[[Fasciola hepatica]]*, *[[Clonorchis sinensis]]*, *[[Diphyllobothrium latum]]*) |
| Eggs of *[[Enterobius vermicularis]]* | Very heavy/large helminth eggs |
| Eggs of *[[Hymenolepis nana]]* | Parasitic larvae (e.g., *[[Strongyloides stercoralis]]*) |
| Eggs of Hookworms (*[[Ancylostoma duodenale]]*, *[[Hookworm Infection\|Necator americanus]]*) |  |

> **Mnemonic for eggs that FLOAT in Saturated Salt Solution:** 
> Remember the acronym **"HATE H"** 
> *   **H** = **H**ookworm (*Ancylostoma duodenale* / *Necator americanus*)
> *   **A** = **A**scaris (*Ascaris lumbricoides* - **Fertilized eggs only!**)
> *   **T** = **T**richuris (*Trichuris trichiura*)
> *   **E** = **E**nterobius (*Enterobius vermicularis*)
> *   **H** = **H**. nana (*Hymenolepis nana*)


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
