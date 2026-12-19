---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 308
---

# Anti-progestins

### Anti-progestins: Mifepristone (RU-486)

**[[Corticosteroid Antagonists#Mifepristone|Mifepristone]]** (also known as RU-486) is the prototype anti-progestin and is classified as a Selective Progesterone Receptor Modulator (SPRM). It is a synthetic steroid compound derived from the 19-norprogestin norethindrone, featuring a dimethyl-aminophenol substituent at the 11Î² position. 

#### Mechanism of Action
*   **Progesterone Antagonism:** Acts as a potent competitive progesterone antagonist at the progesterone receptors. It exerts mainly antagonistic activity, though it may have some weak agonistic effects depending on the context.
*   **Other Receptor Blockade:** It also effectively binds to and blocks both the glucocorticoid receptor and the androgen receptor.
*   **Endocrine Effects:** By blocking glucocorticoid receptors, it removes the feedback inhibition by [[cortisol]] on the [[pituitary gland]], leading to a compensatory increase in the secretion of [[adrenocorticotropic hormone]] (ACTH) and elevated plasma levels of [[adrenal steroids]].
*   **Pregnancy Termination:** It interferes with the [[progesterone]] required to maintain the decidual integrity of the endometrium, leading to detachment of the blastocyst and increasing the sensitivity of the myometrium to [[prostaglandins]].

> [!warning] Diagram Alert
> mechanism of mifepristone and misoprostol in medical termination of pregnancy

#### Pharmacokinetics (ADME)
*   **Absorption:** Orally active, but absolute bioavailability is only about 25% due to high first-pass metabolism.
*   **Distribution:** High plasma protein binding, particularly strongly bound to alpha1-acid glycoprotein, which contributes to its long duration of action.
*   **Metabolism:** Undergoes extensive hepatic metabolism primarily mediated by the **CYP3A4** isoenzyme. Its mono- and didemethylated metabolites are also thought to possess pharmacological activity.
*   **Excretion:** Exhibits a long elimination half-life (t1/2) of approximately 20 to 40 hours. The drug and its metabolites undergo [[enterohepatic circulation]] and are predominantly excreted in the bile and feces.
*   **Drug Interactions:** Mifepristone metabolism can be significantly altered by CYP3A4 inhibitors (e.g., [[erythromycin]], [[ketoconazole]]) and CYP3A4 inducers (e.g., [[rifampin]], [[anticonvulsants]]).

#### Therapeutic Uses
**1.[[Physiology/Jignotes/Contraception/Medical Termination of Pregnancy]]] (Abortifacient)**
Used in combination with a prostaglandin analogue (to induce uterine contractions and ensure expulsion of the detached blastocyst). It provides a medical alternative to surgical termination.
*   **Standard Regimen (Up to 49 days):** A single oral dose of 600 mg mifepristone followed 48 hours later by oral [[misoprostol]] 400 Âµg (or an intramuscular injection of sulprostone or a vaginal gemeprost pessary).
*   **Low-Dose Regimen (Up to 63 days):** A single oral dose of 200 mg mifepristone followed by oral or sublingual misoprostol 800 Âµg.
*   **Success Rate:** Greater than 90%. In the rare event of an incomplete abortion (~1%), surgical curettage is required.

**2. [[Emergency contraception]]**
A single 600 mg dose of mifepristone administered within 72 hours of unprotected intercourse is highly effective in preventing pregnancy.

**3. [[Cushing Syndrome|Cushing's syndrome]]**
Due to its potent antiglucocorticoid activity, it is FDA-approved for controlling [[Diabetes Mellitus|hyperglycemia]] in adults with endogenous Cushing's syndrome and [[type 2 diabetes mellitus]] who have ectopic ACTH secretion or inoperable adrenal carcinoma and have failed to respond to other treatments.

**4. Induction of labour**
By blocking the relaxant effect of progesterone on the pregnant [[uterus]], it can promote labour. It is occasionally used for inducing labour in cases of [[intrauterine fetal death]] or abnormal fetuses.

**5. Other Potential Uses (Off-label)**
Being investigated for the treatment of [[endometriosis]], uterine fibroids, hormone-dependent [[breast cancer]], and [[meningioma]] (which often contain progesterone receptors or glucocorticoid receptors).

#### Adverse Effects and Toxicity
*   **Common Gynecological and GI Effects:** Severe vaginal bleeding (which lasts 8 to 17 days and rarely requires blood transfusion), [[Chronic abdominal pain|abdominal pain]], severe uterine cramps, nausea, vomiting, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], and headache.
*   **Black-Box Warning (Infection and Bleeding Risk):** Mifepristone carries a serious risk of fatal infections and bleeding when used for medical abortion. Cases of fulminant [[septic shock]] caused by anaerobic organisms, particularly **Clostridium sordellii**, have been reported. This is attributed to the combined effects of uterine infection and drug-induced [[immunosuppression]] due to glucocorticoid receptor blockade.
*   **Adrenal Insufficiency:** High doses can precipitate [[adrenal insufficiency]] due to antiglucocorticoid activity.

#### Contraindications
*   Contraindicated in patients receiving chronic glucocorticoid therapy.
*   Suspected [[ectopic pregnancy]] (unless being specifically medically managed alongside [[methotrexate]]).
*   Presence of an intrauterine device (IUD).
*   Hemorrhagic disorders or concurrent anticoagulant therapy.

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
