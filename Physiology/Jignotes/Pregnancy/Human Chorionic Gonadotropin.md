---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1068
---

# Human Chorionic Gonadotropin

### Human Chorionic Gonadotropin (hCG)

Human Chorionic Gonadotropin (hCG) is a vital glycoprotein hormone predominantly associated with the establishment and maintenance of early pregnancy.

#### Source and Synthesis
*   **Primary Source:** hCG is primarily secreted by the syncytiotrophoblast cells of the placenta.
*   **Onset of Secretion:** The syncytiotrophoblast starts producing hCG rapidly, between 6 to 8 days following [[fertilization]].
*   **Other Sources:** Small amounts of hCG are also normally produced by the fetal liver and fetal kidneys.

#### Chemical Structure
*   **Composition:** It is a glycoprotein that contains [[galactose]] and hexosamine.
*   **Subunits:** hCG is composed of two distinct subunits, the alpha subunit (Î±) and the beta subunit (Î²).
    *   ***Alpha (Î±) subunit:*** Has a molecular weight of 18,000 and is structurally identical to the Î± subunits of [[luteinizing hormone]] (LH), [[follicle-stimulating hormone]] (FSH), and [[thyroid-stimulating hormone]] (TSH).
    *   ***Beta (Î²) subunit:*** Has a molecular weight of 28,000, contains 145 amino acids, and is highly specific to hCG, conferring its unique biological specificity and immunological distinguishability. 

> [!warning] Diagram Alert
> diagram illustrating the heterodimeric structure of the hCG molecule showing the common alpha subunit and the specific beta subunit

#### Pattern of Secretion During Pregnancy
*   **Early Detection:** hCG appears in the maternal plasma as early as the 6th day after fertilization. 
*   **Exponential Rise:** During the first trimester, blood hCG levels are extremely stable and double approximately every 2 days.
*   **Peak Levels:** The concentration reaches its peak around the 60th to 70th day (10 to 12 weeks) of gestation, reaching levels of about 5 mg/mL.
*   **Decline and Plateau:** After this peak, the concentration decreases to about 75% at 25 weeks and remains steadily at that level until term.

#### Physiological Functions of hCG
1.  **Maintenance of the Corpus Luteum:** hCG is primarily luteinizing and luteotropic. Its most critical role is to stimulate the [[corpus luteum]] to continue secreting [[estrogen]] and [[progesterone]]. This prevents [[menstruation]] and maintains the endometrium until the placenta matures enough to take over steroid production by 10 to 12 weeks.
2.  **Fetal Testicular Development:** In the male fetus, hCG acts similarly to adult luteinizing hormone (LH). It stimulates the interstitial cells of Leydig in the fetal testes to secrete [[testosterone]], which is essential for the embryological development of male sex organs.
3.  **Placental Steroidogenesis:** hCG facilitates and helps regulate placental steroidogenesis.

#### Clinical and Applied Aspects
*   **Pregnancy Diagnosis:** Because the beta subunit is specific to hCG, pregnancy tests rely on the immunological detection of this subunit in maternal urine or plasma. It can be detected in the urine as early as 14 days after conception.
*   **Tumor Marker:** Since hCG is not absolutely specific to pregnancy, its abnormal elevation serves as a tumor marker. High levels are seen in conditions yielding false-positive pregnancy results, such as [[hydatidiform mole]], [[choriocarcinoma]] (choriano epithelioma), [[teratoma of testis]], and various gastrointestinal tumors.

#### Types of Pregnancy Tests
Pregnancy tests heavily rely on the detection of urinary hCG. 

| Category | Test Name | Principle/Mechanism |
| :--- | :--- | :--- |
| **Immunological Tests** | Haemagglutination test | Urine mixed with hCG antiserum; sheep RBCs coated with hCG added. No agglutination = positive pregnancy. |
| | Latex agglutination test | Urine mixed with hCG antiserum; hCG-coated latex particles added. No agglutination = positive pregnancy. |
| | One Step Immunoassay Test | Strip test where hCG antibodies mixed with dye develop a colored band indicating pregnancy. |
| **Advanced Assays** | [[Enzyme-Linked Immunosorbent Assay\|ELISA]] (Enzyme-Linked Immunosorbent Assay) | Highly sensitive; detects minute quantities of hCG to confirm pregnancy at very early stages. |
| | [[Radioimmunoassay]] (RIA) | Highly sensitive test allowing for very early detection of hCG levels. |

*Note: Biological tests are primarily of historical significance and are no longer performed today.*
*   **Aschheim-Zondek test:** Uses immature female mice (5 days); positive result shows hemorrhagic and luteinized follicles.
*   **Friedman test:** Uses a virgin female rabbit (2 days); positive result shows ovulatory changes in the ovary.
*   **Galli-Mainini test:** Uses male frog *Rana* (3 hours); positive result shows spermatozoa in urine.

#### Mnemonic for hCG Functions
**H.C.G.**
*   **H**alts the degradation of the corpus luteum
*   **C**auses testosterone production in male fetuses (via [[Leydig cells]])
*   **G**enerates positive results on pregnancy tests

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
