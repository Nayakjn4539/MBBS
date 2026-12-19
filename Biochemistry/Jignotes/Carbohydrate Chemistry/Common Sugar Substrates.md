---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 192
---

# Common Sugar Substrates

### Overview of Sugar Substrates
[[Carbohydrates]] are widely distributed in plants and animals and act as the principal dietary source of energy, structural components, and precursors for other organic compounds. In the human body, these sugar substrates are broadly divided based on their chain length and complexity into [[monosaccharides]], [[disaccharides]], oligosaccharides, and polysaccharides. 

> [!warning] Diagram Alert
> classification of biologically important common sugar substrates

### Monosaccharides (Simple Sugars)
Monosaccharides are the simplest group of carbohydrates, containing a single polyhydroxy aldehyde or ketone unit, and cannot be further hydrolyzed. They are classified based on the number of carbon atoms they possess.

#### Trioses and Tetroses
*   **Glyceraldehyde**: An aldotriose that serves as the simplest reference carbohydrate. Its phosphorylated form, glyceraldehyde 3-phosphate, is an essential intermediate in [[glycolysis]].
*   **Dihydroxyacetone**: A ketotriose whose phosphate derivative is also a vital intermediate in glycolysis.
*   **D-Erythrose**: An aldotetrose whose 4-phosphate derivative is a key intermediate in the [[hexose monophosphate shunt]] (HMP shunt).

#### Pentoses
[[Pentoses]] are five-carbon sugars of immense structural and metabolic importance.
*   **D-Ribose**: A vital structural component of [[ribonucleic acid]] (RNA) and essential nucleotide coenzymes such as [[Adenosine Triphosphate|ATP]], [[NAD]], and NADP.
*   **D-Deoxyribose**: Formed by the removal of oxygen from the 2nd position of ribose; it is a fundamental constituent of deoxyribonucleic acid (DNA).
*   **D-Ribulose**: An important ketopentose metabolite produced during the oxidative phase of the pentose phosphate pathway.
*   **L-Xylulose**: An intermediate in the [[uronic acid pathway]] which is excreted in the urine in patients with [[Pentoses#Essential Pentosuria|essential pentosuria]].

#### Hexoses
[[Common Sugar Substrates#Hexoses|Hexoses]] are six-carbon sugars and represent the most abundant dietary and metabolic fuels.

| Hexose Sugar | Type | Biochemical and Clinical Importance |
| :--- | :--- | :--- |
| **D-Glucose** | Aldohexose | The primary "sugar fuel" of life and the main source of energy for the brain and erythrocytes. It is the universal fuel for the fetus and is stored as [[glycogen]]. Excreted in the urine in [[diabetes mellitus]]. |
| **D-Fructose** | Ketohexose | Found in fruit juices and honey. It is the sweetest sugar and serves as the primary energy source for spermatozoa in [[seminal fluid]]. Converted to glucose in the liver. |
| **D-Galactose** | Aldohexose | A constituent of [[lactose]] (milk sugar), [[glycolipids]], [[Mucopolysaccharides#Proteoglycans\|proteoglycans]], and [[glycoproteins]]. Failure of its metabolism leads to the metabolic disorder [[galactosemia]]. |
| **D-Mannose** | Aldohexose | Found in plant polysaccharides and is a major constituent of animal glycoproteins and [[mucoproteins]]. |

*Mnemonic to remember the major Hexoses:* **G**irls **G**et **M**ore **F**un!
(**G**lucose, **G**alactose, **M**annose, **F**ructose)

### Disaccharides
Disaccharides consist of two monosaccharide units linked together by a glycosidic bond. They are clinically divided into reducing and non-reducing sugars based on the availability of a free aldehyde or ketone group.

| Disaccharide | Composition | Linkage | Biochemical and Clinical Importance |
| :--- | :--- | :--- | :--- |
| **[[Maltose]]** | Glucose + Glucose | $\alpha$(1→4) | A reducing sugar formed as an intermediary in the acid or enzymatic hydrolysis of [[starch]]. |
| **Lactose** | Galactose + Glucose | $\beta$(1→4) | The principal sugar of milk. Digested by lactase; deficiency leads to [[lactose intolerance]] resulting in osmotic diarrhea and flatulence. |
| **[[Sucrose]]** | Glucose + Fructose | $\alpha$(1→2) | Commonly known as cane sugar or table sugar. It is a non-reducing sugar because both anomeric carbons are involved in the linkage. |
| **[[Lactulose]]** | Galactose + Fructose | $\beta$(1→4) | A synthetic, non-digestible ketodisaccharide. Fermented by intestinal bacteria to lower gut pH. Used clinically as an osmotic laxative and to treat hepatic encephalopathy by reducing plasma ammonia. |
| **[[Disaccharides#Trehalose\|Trehalose]]** | Glucose + Glucose | $\alpha$(1→1) | A non-reducing sugar found in yeast, fungi, and the hemolymph of insects. |

*Mnemonic to remember Disaccharide compositions:* 
**SuGluFru, LaGalGlu, MaGluGlu**
*   **Su**crose = **Glu**cose + **Fru**ctose
*   **La**ctose = **Gal**actose + **Glu**cose
*   **Ma**ltose = **Glu**cose + **Glu**cose

### Important Sugar Derivatives 
Sugars can be oxidized, reduced, or substituted to form biologically important derivatives.

#### Sugar Alcohols (Polyols)
Formed by the reduction of the carbonyl group of monosaccharides. 
*   **Sorbitol**: Derived from glucose. Accumulates in the lenses of patients with poorly controlled diabetes mellitus, leading to osmotic damage and the development of diabetic cataracts.
*   **[[Mannitol]]**: Derived from mannose. Used medically as an [[osmotic diuretic]] to reduce [[cerebral edema]] and intracranial pressure.
*   **Galactitol** (Dulcitol): Derived from galactose. Accumulates in patients with galactosemia, contributing to cataract formation.

#### Sugar Acids and Amino Sugars
*   **[[Glucuronic Acid]]**: Formed by the oxidation of the C-6 carbon of glucose. It is highly water-soluble and plays a critical role in detoxification (conjugation of bilirubin, steroids, and drugs) to facilitate their excretion.
*   **[[N-Acetylneuraminic acid]] (NANA)**: Also known as sialic acid, it is a 9-carbon derivative of N-acetylmannosamine and pyruvic acid. It is an essential component of cell membrane glycoproteins and [[gangliosides]].
*   **Glucosamine** and **Galactosamine**: Formed by replacing a hydroxyl group with an amino group. Essential structural building blocks of [[glycosaminoglycans]] (e.g., [[hyaluronic acid]], [[chondroitin sulfate]]).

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
