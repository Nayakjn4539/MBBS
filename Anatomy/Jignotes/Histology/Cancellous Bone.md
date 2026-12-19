---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 82
---

# Cancellous Bone

### Cancellous Bone (Histology)

**Cancellous bone**, also commonly referred to as **spongy bone** or **trabecular bone**, is a highly porous, specialized type of [[connective tissue]] characterized by a sponge-like appearance. It forms the internal structural framework of many bones, balancing the need for structural strength with weight reduction. 

#### Locations
*   **Long bones**: Forms the inner core of the **[[epiphyses]]** (ends of the long bones).
*   **Short bones**, **flat bones**, and **irregular bones**: Forms the internal bulk of the bone (e.g., the diploë of skull bones). 
*   *Note:* All spongy bones are externally enveloped by a thin protective layer of **[[compact bone]]**.

#### Gross Appearance
*   Appears as an open, sponge-like meshwork composed of interconnected bony spicules, plates, or rods known as **trabeculae**. 
*   The numerous cavities and spaces between the trabeculae are filled with **[[bone marrow]]** (either **red bone marrow** or **yellow bone marrow**).

#### Microscopic & Histological Features
*   **Absence of Haversian system**: Unlike compact bone, the trabeculae of cancellous bone do not typically contain osteons (Haversian systems) because the bony plates are thin (<0.4 mm in thickness).
*   **Lamellae**: The bony matrix is arranged in parallel lamellae rather than concentric cylinders. 
*   **[[Osteocytes]]**: The mature bone cells, or osteocytes, are housed within small cavities in the matrix called **lacunae**.
*   **Canaliculi**: Fine, radiating microscopic canals connect adjacent lacunae. These contain the cytoplasmic processes of the osteocytes and facilitate intercellular communication and nutrient transport.
*   **[[Endosteum]]**: The outer surface of the trabeculae is lined by a thin membrane called the endosteum. This lining contains a highly active layer of **[[osteoblasts]]** (bone-forming cells), **[[osteoclasts]]** (bone-resorbing cells), and **osteoprogenitor cells**.

> [!warning] Diagram Alert
> transverse section of cancellous bone showing interconnected trabeculae, lacunae housing osteocytes, endosteal lining, and intervening bone marrow spaces

#### Nutrition and Blood Supply
*   Because thin trabeculae lack internal blood vessels (no central Haversian canals), the osteocytes rely entirely on **canalicular diffusion**. 
*   Nutrients diffuse directly from the highly vascular **bone marrow** spaces, traversing the canaliculi to reach the deeply embedded osteocytes.

#### Functional Architecture (Trajectorial Theory)
The arrangement of trabeculae is not random; it is highly organized to resist mechanical stress, a concept known as the **trajectorial theory**. 
*   **Pressure lamellae**: Arranged parallel to the lines of weight transmission.
*   **Tension lamellae**: Arranged at right angles to the pressure lamellae to resist bending forces.
*   *Clinical Correlation:* This structural orientation provides maximum strength against compression and shear forces while minimizing the overall weight of the skeleton.

#### Comparison: Compact Bone vs. Cancellous Bone

| Feature | Compact Bone | Cancellous Bone |
| :--- | :--- | :--- |
| **Location** | Shaft (**diaphysis**) of long bones and outer shell of all bones | Ends (**epiphyses**) of long bones, core of short/flat/irregular bones |
| **Nature** | Hard, dense, and ivory-like | Highly porous and sponge-like |
| **Lamellae Arrangement** | Arranged in concentric cylinders forming **Haversian systems** (osteons) | Arranged in a meshwork of **trabeculae**; true osteons are absent |
| **Bone Marrow Spaces** | Central medullary cavity only (contains primarily yellow bone marrow after puberty) | Numerous interspersed cavities filled with red bone marrow (active hemopoiesis) |
| **Nutrition** | Through central **Haversian canals** and **Volkmann's canals** | Direct diffusion from the adjacent marrow via **canaliculi** |

#### Mnemonic for Cancellous Bone Features
Remember the word **SPONGE**:
*   **S** - **Spaces** filled with marrow
*   **P** - **Plates** and rods (trabeculae)
*   **O** - **Osteocytes** in lacunae
*   **N** - **No osteons** (no Haversian systems)
*   **G** - **Generates blood** (houses red bone marrow)
*   **E** - **Endosteum** covering the trabeculae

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
