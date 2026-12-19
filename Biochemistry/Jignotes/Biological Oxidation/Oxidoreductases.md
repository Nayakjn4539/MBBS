---
status: pending
tags: []
subject: Biochemistry
topic: Biological Oxidation
up: 248
---

# Oxidoreductases

Oxidoreductases represent **Class I** of the international enzyme classification system. They are the fundamental biocatalysts responsible for biological oxidation and reduction reactions. By definition, these enzymes catalyze the transfer of electrons or hydrogen atoms from one molecule (the donor/reductant) to another (the acceptor/oxidant). 

The general reaction can be represented as:
**$AH_2$ (Reduced) + $B$ (Oxidized) $\rightleftharpoons$ $A$ (Oxidized) + $BH_2$ (Reduced)**

> [!warning] Diagram Alert
> Flowchart showing the broad classification of Oxidoreductases into four main sub-categories: Dehydrogenases, Oxidases, Oxygenases, and Hydroperoxidases

To easily remember the four main subclasses of Oxidoreductases, use the mnemonic **"HODO"**:
*   **H** - [[Hydroperoxidases]]
*   **O** - [[Oxidases]]
*   **D** - Dehydrogenases
*   **O** - [[Oxygenases]]

---

#### 1. Dehydrogenases
These enzymes catalyze the removal of hydrogen from a substrate but **do not use molecular oxygen as a direct hydrogen acceptor**. Instead, they rely on specific coenzymes to act as intermediate electron acceptors. 

*   **Pyridine-linked Dehydrogenases:** Transfer a hydride ion ($H^-$) to NAD+ or NADP+, releasing a free proton ($H^+$). 
    *   *Examples:* [[Lactate dehydrogenase]] (anaerobic glycolysis), [[Glucose-6-phosphate dehydrogenase]] (HMP shunt), and Glycerol-3-phosphate dehydrogenase.
*   **Flavin-linked Dehydrogenases:** Contain tightly bound FMN or FAD prosthetic groups. They remove $2H^+$ and $2e^-$ from the substrate to form $FMNH_2$ or $FADH_2$.
    *   *Examples:* Succinate dehydrogenase (TCA cycle), Acyl CoA dehydrogenase ($\beta$-oxidation).

Depending on their relationship with oxygen, they are functionally divided into:

| Feature | Aerobic Dehydrogenases | Anaerobic Dehydrogenases |
| :--- | :--- | :--- |
| **Interaction with $O_2$** | Can react directly with molecular $O_2$. | Cannot react directly with molecular $O_2$. |
| **Electron Acceptor** | Transfer electrons to flavoproteins, which are auto-oxidizable. | Transfer electrons to NAD+ or flavoproteins, which are then oxidized via the [[electron transport chain]]. |
| **Byproduct** | Forms [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]] ($H_2O_2$), which is catabolized by catalase. | Forms $NADH + H^+$ or $FpH_2$; **never** produces $H_2O_2$. |
| **Examples** | L-amino acid oxidase, Xanthine oxidase. | Most major dehydrogenases in glycolysis and TCA cycle. |

---

#### 2. Oxidases
Oxidases catalyze the removal of hydrogen from a substrate using **molecular oxygen ($O_2$) as the direct hydrogen acceptor**. The oxygen is reduced to either water ($H_2O$) or hydrogen peroxide ($H_2O_2$).

*   **Examples forming $H_2O$:** 
    *   Cytochrome C oxidase (Complex IV of the electron transport chain) - The terminal electron acceptor reducing $O_2$ to $H_2O$.
*   **Examples forming $H_2O_2$:**
    *   Monoamine oxidase.
    *   Xanthine oxidase.

---

#### 3. Oxygenases
Unlike oxidases, oxygenases directly **incorporate molecular oxygen atoms into the substrate molecule** itself. They are not primarily concerned with energy production.

*   **Monooxygenases (Hydroxylases):** Incorporate only **one oxygen atom** into the substrate (often creating a hydroxyl group), while the other oxygen atom is reduced to form water. They require a co-substrate (like NADPH) to furnish hydrogen atoms.
    *   *Examples:* [[Cytochrome P450]] (critical for xenobiotic detoxification and steroid synthesis), [[Phenylalanine hydroxylase]], Tyrosine hydroxylase, and Tryptophan hydroxylase.
*   **Dioxygenases:** Incorporate **both oxygen atoms** into the substrate.
    *   *Examples:* Homogentisate oxidase (tyrosine degradation), Tryptophan 2,3-dioxygenase.

---

#### 4. Hydroperoxidases
These enzymes use hydrogen peroxide ($H_2O_2$) or an organic peroxide as their substrate (hydrogen acceptor). They are vital for cellular defense mechanisms, protecting the body against [[oxidative stress]] induced by free radicals and reactive oxygen species.

*   **[[Catalase]]:** Found predominantly in [[peroxisomes]]. It uses one molecule of $H_2O_2$ as an electron donor and another as an electron acceptor, converting $H_2O_2$ into water and molecular oxygen.
*   **Peroxidases:** Require a separate electron donor (like reduced glutathione) to reduce $H_2O_2$ or organic peroxides to water.
    *   *Example:* Glutathione peroxidase (a selenium-containing enzyme critical in [[Red Cells|erythrocytes]] to prevent cell membrane lipid peroxidation).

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
