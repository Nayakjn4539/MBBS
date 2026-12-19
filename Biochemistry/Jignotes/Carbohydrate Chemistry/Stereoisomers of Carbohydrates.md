---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 154
---
# Stereoisomers of Carbohydrates

### Stereoisomerism in Carbohydrates
Isomerism is a prominent feature of [[carbohydrates]] due to the presence of one or more asymmetric carbon atoms (chiral centers). A carbon atom is considered asymmetric when it is attached to four different groups or atoms. 

The number of possible stereoisomers for a carbohydrate depends on the number of asymmetric carbon atoms ($n$) and can be calculated using the formula **$2^n$**. For example, [[glucose]] has 4 asymmetric carbon atoms, yielding $2^4 = 16$ possible isomers.

> [!warning] Diagram Alert
> straight chain and ring structures of d-glucose highlighting the asymmetric carbon atoms

---

### 1. Enantiomers (D and L Isomerism)
Enantiomers are special types of stereoisomers that are non-superimposable mirror images of each other. 
*   The assignment of a sugar into the **D-form** or **L-form** depends on the spatial orientation of the hydroxyl group (-OH) on the **penultimate carbon atom** (the highest numbered asymmetric carbon, which is the carbon adjacent to the terminal primary alcohol group).
*   In the **D-isomer**, the -OH group on the reference carbon is on the **right** side.
*   In the **L-isomer**, the -OH group on the reference carbon is on the **left** side.
*   *Clinical Note:* The vast majority of sugars occurring in mammalian metabolism are D-sugars (e.g., D-glucose).

| Feature | D-Isomers | L-Isomers |
| :--- | :--- | :--- |
| **Orientation of -OH** | Right side of the penultimate carbon | Left side of the penultimate carbon |
| **Biological Prevalence** | Most abundant in the human body | Rarely found in mammalian tissues |
| **Example** | D-glucose, D-galactose | L-fucose, L-iduronic acid |

### 2. Optical Isomerism (+ and -)
When a beam of plane-polarized light is passed through a solution of an optical isomer, the plane of light gets rotated. 
*   **Dextrorotatory (+ or d):** Rotates the plane of polarized light to the **right**.
*   **Levorotatory (- or l):** Rotates the plane of polarized light to the **left**.
*   *Note:* The D and L designations represent spatial configuration, not optical activity. For example, D-fructose is naturally levorotatory (-), while D-glucose is dextrorotatory (+).

### 3. Epimers
Epimers are isomers that differ in the spatial configuration of the -OH and -H groups around **only one specific carbon atom** (other than the anomeric carbon).
*   **C-2 Epimers:** Differ at carbon 2. Example: Glucose and [[Mannose]].
*   **C-4 Epimers:** Differ at carbon 4. Example: Glucose and [[Galactose]].

> **Mnemonic for Epimers:**
> *   **M**annose has **two** 'n's $\rightarrow$ **C-2** epimer of glucose.
> *   **Gal**actose sounds like **Galax**y **4** $\rightarrow$ **C-4** epimer of glucose.

### 4. Anomers
Cyclization of a linear monosaccharide creates a new chiral center at the carbonyl carbon (C-1 for aldoses, C-2 for ketoses). This newly created asymmetric carbon is called the anomeric carbon. The isomers formed are known as anomers.
*   **$\alpha$-anomer:** The -OH group attached to the anomeric carbon is **below** the plane of the ring.
*   **$\beta$-anomer:** The -OH group attached to the anomeric carbon is **above** the plane of the ring.

> [!warning] Diagram Alert
> alpha-d-glucose and beta-d-glucose structures comparing the hydroxyl group position on carbon 1

---

### Structural Variations of Carbohydrates

#### A. Aldose-Ketose Isomerism (Functional Isomerism)
Carbohydrates can have identical chemical formulas but differ in their functional groups.
*   **Aldose:** Contains an aldehyde group at carbon 1 (e.g., Glucose, Galactose).
*   **Ketose:** Contains a keto group at carbon 2 (e.g., [[Fructose]]).
*   *Example:* Both D-glucose (an aldose) and D-fructose (a ketose) share the chemical formula $C_6H_{12}O_6$.

#### B. Ring Structures (Pyranose and Furanose Forms)
In aqueous solutions, pentoses and hexoses tend to form stable ring structures rather than remaining as open chains.
*   **Pyranose Ring:** A 6-membered ring consisting of 5 carbon atoms and 1 oxygen atom. It resembles the organic molecule *pyran*. Glucose typically exists in the pyranose form (Glucopyranose).
*   **Furanose Ring:** A 5-membered ring consisting of 4 carbon atoms and 1 oxygen atom. It resembles the organic molecule *furan*. Fructose commonly exists in the furanose form (Fructofuranose).

| Ring Type | Number of Atoms in Ring | Resembles | Common Example |
| :--- | :--- | :--- | :--- |
| **Pyranose** | 6 (5 carbons + 1 oxygen) | Pyran | D-glucopyranose |
| **Furanose** | 5 (4 carbons + 1 oxygen) | Furan | D-fructofuranose |

---

### Mutarotation
[[Stereoisomers of Carbohydrates#Mutarotation|Mutarotation]] is defined as the spontaneous change in the specific optical rotation of an optically active sugar when it is dissolved in water. 
*   It occurs because the $\alpha$ and $\beta$ anomers interconvert via the open-chain form until they reach a state of equilibrium.
*   For example, when crystalline **$\alpha$-D-glucose** (+112.2°) or **$\beta$-D-glucose** (+18.7°) is dissolved in water, their specific rotations gradually change to a stable equilibrium value of **+52.7°**.
*   At equilibrium, the solution contains approximately 63% $\beta$-anomer, 36% $\alpha$-anomer, and <1% of the open-chain form.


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
