---
status: pending
tags: []
subject: Dermatology
topic: Sexually Transmitted Infections
up: 112
---

# Gonococcal Infections

**Etiology**
Gonorrhea is caused by *[[Neisseria gonorrhoeae]]*, a Gram-negative, kidney-shaped intracellular diplococcus. It primarily affects the mucous membranes, leading to localized disease, but can spread to cause severe systemic manifestations.

**Clinical Features**

*Localized Infections*
*   **[[Gonococcal Urethritis]]**: Features a short incubation period of 1 to 5 days. Patients typically present with a profuse, creamy, or purulent urethral discharge accompanied by dysuria.
*   **Primary Gonococcal Dermatitis**: A rare presentation occurring after direct primary inoculation of the skin. It presents as grouped pustules on an erythematous base (often on the finger, simulating a herpetic whitlow) or as an ascending lymphangitis of the penis. 

*Disseminated Gonococcal Infection (DGI) / Gonococcemia*
Dissemination occurs frequently in women harboring asymptomatic anogenital infections. Systemic spread is particularly triggered during pregnancy or [[menstruation]].
*   **Systemic Symptoms**: Manifests with bouts of fever, chills, malaise, migratory polyarthralgia, myalgia, and [[Tenosinobvitis#Tenosynovitis|tenosynovitis]].
*   **Cutaneous Manifestations**: Begins as tiny erythematous macules that evolve into tender vesicopustules on a deeply erythematous or hemorrhagic base. These purpuric lesions characteristically occur in an acral distribution (on the palms and soles) and over the joints.
*   **Complications**: Can include [[myocarditis]], [[pericarditis]], [[Infective Endocarditis|endocarditis]], meningitis, and liver function abnormalities. 

*Mnemonic for the clinical triad of Disseminated Gonococcal Infection:* **TAP**
*   **T**enosynovitis
*   **A**rthralgia / Arthritis (migratory)
*   **P**ustules (hemorrhagic, acrally located)

> *Clinical Pearl: In patients with severe or recurrent gonococcemia, an underlying complement deficiency (especially of the late components C5, C6, C7, or C8) should be strongly suspected and investigated.*

**Investigations and Diagnosis**

> [!warning] Diagram Alert
> gram stain showing gram-negative intracellular diplococci within polymorphonuclear leukocytes

*   **Gram Stain**: Examination of exudate from urethral or endocervical discharge reveals polymorphonuclear leukocytes containing Gram-negative, kidney-shaped intracellular diplococci. Smears are highly sensitive for diagnosing males. However, in females, smears are negative in about a third of infected patients, making culture essential.
*   **Nucleic Acid Amplification Test (NAAT)**: A highly specific and sensitive diagnostic test, utilizing a first-void urine sample.
*   **Culture**: Specimens should be grown on Modified Thayer-Martin medium, a selective medium designed specifically for isolating gonococci. 

*Mnemonic for the antibiotic contents in Modified Thayer-Martin medium:* **V**ery **C**arefully **N**ame **T**hem (**VCNT**)
*   **V**ancomycin (inhibits Gram-positive organisms)
*   **C**olistin (inhibits Gram-negative organisms)
*   **N**ystatin (inhibits fungi)
*   **T**rimethoprim (inhibits Proteus species)

**Differential Diagnosis**

| Feature | Gonococcal Urethritis | Chlamydial Urethritis |
| :--- | :--- | :--- |
| **Incubation Period** | 1–5 days | Longer (variable) |
| **Discharge** | Profuse, creamy and purulent | Mucoid, scanty |
| **Gram Stain Findings** | Polymorphs and Gram-negative diplococci | Only polymorphs seen |

*Reference:*

**Treatment**

Treatment regimens must account for the rising incidence of drug-resistant *Neisseria gonorrhoeae* (resistant to penicillins, sulfonamides, quinolones, tetracyclines, and macrolides).

*   **Uncomplicated Infection**:
    *   [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]] 125 mg to 500 mg IM as a single dose (dosing may increase up to 1g IM for patients >150 kg).
    *   Alternatively, an oral regimen of Cefixime 400 mg as a single dose can be curative.
*   **Complicated Infection**:
    *   Ceftriaxone 1 g IM once daily for 7 days OR Cefixime 400 mg twice daily for 7 days.
*   **Co-infection Coverage**:
    *   Because co-infection with *[[Chlamydia trachomatis]]* is common and difficult to definitively rule out clinically, presumptive dual treatment is standard. This involves adding [[Doxycycline]] 100 mg BD for 7 days OR [[Azithromycin]] 1 g oral stat single dose.
*   **General Measures**: Patients should maintain sexual abstinence until the infection is cured, ensure contact tracing and treatment of all sexual partners, and avoid alcohol and heavy physical work during recovery.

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
