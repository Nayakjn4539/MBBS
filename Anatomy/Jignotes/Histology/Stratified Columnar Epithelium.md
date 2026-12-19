---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 53
---

# Stratified Columnar Epithelium

Stratified columnar epithelium is a relatively rare type of epithelial tissue composed of multiple layers of cells, where only the most superficial layer features cells with a distinct columnar shape. 

#### Morphology and Histological Features
*   **Layering:** It is typically a two-layered thick epithelium (though it can occasionally have more layers).
*   **Basal Cells:** The deeper cells resting directly on the basal lamina are typically cuboidal cells. 
*   **Superficial Cells:** The cells situated at the free (apical) surface are columnar cells.
*   **Regeneration:** Unlike [[stratified squamous epithelium]], there is no continuous progression of form from the base to the surface, but the tissue retains the ability to repair itself if damaged.

> [!warning] Diagram Alert
> illustration showing a cross-section of stratified columnar epithelium with a basal layer of cuboidal cells resting on a basement membrane and a superficial layer of tall columnar cells

#### Primary Functions
This specific tissue arrangement caters to anatomical regions requiring a dual mechanism of structural support and glandular conduit capability:
1.  **Barrier and Protection:** The stratified nature provides considerably more strength and mechanical protection to the underlying tissues than a single-layered [[simple epithelium]]. 
2.  **Conduit Function:** It acts as a robust lining that provides a safe passage for various glandular secretions.

#### Anatomical Locations
Because of its specialized dual function, stratified columnar epithelium is found in highly specific, restricted zones within the human body:
*   **Excretory Ducts:** The walls of the larger excretory ducts of some [[exocrine glands]], including [[salivary glands]], [[sweat glands]], and the [[pancreas]].
*   **Ocular Region:** The fornix of conjunctiva in the eye.
*   **Reproductive/Urinary Tract:** Portions of the male [[urethra]], specifically the cavernous urethra (also known as the spongy urethra).

#### Summary of Stratified Columnar Epithelium

| Feature | Description |
| :--- | :--- |
| **Superficial Cells** | Columnar cells |
| **Basal Cells** | Cuboidal cells |
| **Base Support** | Basal lamina |
| **Main Functions** | Protection, barrier formation, and passage for secretions |
| **Key Locations** | Large ducts of salivary glands and pancreas, fornix of conjunctiva, male cavernous urethra |

#### Mnemonic for Locations
To remember the specific locations of Stratified Columnar Epithelium, use the mnemonic **"MUDCS"** (Mud-C-S):
*   **M**ale **U**rethra (cavernous part)
*   **D**ucts of glands (large ones)
*   **C**onjunctiva (fornix)
*   **S**alivary/ **S**weat glands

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
