---
status: pending
tags: []
subject: Microbiology
topic: Parasitic
up: 280
---
# Trichomonas Vaginalis

Trichomonas vaginalis is a pathogenic, flagellated protozoan parasite and the most common cause of non-viral [[sexually transmitted diseases]] (STDs) worldwide. It exclusively inhabits the urogenital tract of humans and is responsible for causing [[trichomoniasis]].

#### **Classification and Habitat**
*   **Phylum**: Protozoa
*   **Class**: Trichomonadea
*   **Order**: Trichomonadida
*   **Family**: Trichomonadidae
*   **Habitat**: 
    *   **Females**: [[Vagina]] and [[urethra]].
    *   **Males**: Urethra, [[prostate gland]], and [[seminal vesicles]].

---

#### **Morphology**
A hallmark feature of the *Trichomonas* genus is the **complete absence of a cyst stage**. It exists **only** in the trophozoite form.

> [!warning] Diagram Alert
> schematic drawing of the pear-shaped Trichomonas vaginalis trophozoite showing the anterior flagella, undulating membrane, costa, central nucleus, and protruding axostyle

*   **Shape and Size**: Pear-shaped (pyriform), measuring 10–20 µm in length.
*   **Motility**: Exhibits a characteristic rapid, **jerky motility** or **twitching motility**.
*   **Flagella**: Possesses 5 [[flagella]] in total:
    *   **Four anterior flagella** extending freely.
    *   **One posterior flagellum** that runs along the outer edge of the undulating membrane.
*   **Undulating Membrane**: Extends only up to the **middle** of the trophozoite body (unlike *Pentatrichomonas hominis*, where it extends throughout the body). It is supported by a rod-like base structure called the **costa**.
*   **Axostyle**: A rigid structure running down the midline of the parasite, projecting from the pointed posterior end. It serves as an anchoring and tissue-damaging organelle.
*   **Nucleus**: Single, large, oval nucleus located at the anterior end with a central karyosome.
*   **Cytoplasm**: Contains dense siderophore granules clustered along the axostyle. 
*   **Metabolism**: Lacks typical mitochondria; instead, it relies on a specialized organelle called the **hydrogenosome** for energy metabolism (fermentative carbohydrate utilization). It cannot synthesize [[fatty acids]], sterols, purines, or pyrimidines de novo.

---

#### **Life Cycle**
*   **Host**: Humans are the only natural host. No intermediate host is required.
*   **Infective Form**: Trophozoite.
*   **Mode of Transmission**: 
    *   Primarily via **sexual intercourse**.
    *   Rarely via contaminated fomites (e.g., towels) since the trophozoite is highly sensitive to desiccation and dies quickly outside the human body.
*   **Replication**: Multiplies by **longitudinal binary fission**.

---

#### **Pathogenesis and Risk Factors**
*   **Incubation Period**: 4 to 28 days.
*   **Pathogenesis**: The trophozoites bind to the vaginal epithelium or urethral epithelium using metabolic enzymes such as adhesins, proteolytic enzymes, and erythrocyte binding proteins. 
*   **Predisposing Factors**:
    *   A normal, healthy vagina has an acidic pH (~4.0) maintained by *Lactobacillus*, which suppresses *Trichomonas vaginalis*.
    *   An alteration in vaginal flora and a **vaginal pH > 4.5** strongly favor colonization and infection.

---

#### **Clinical Features**

**In Females:**
*   **[[Vulvovahinitis#Vulvovaginitis|Vulvovaginitis]]**: Inflammation of the [[vulva]] and vagina.
*   **Vaginal Discharge**: Characteristic copious, **yellowish-green, frothy, and malodorous (fishy-smelling)** discharge.
*   **Symptoms**: Severe pruritus (itching), dysuria (painful urination), and [[dyspareunia]] (pain during sexual intercourse).
*   **Colpitis macularis**: Also known as **"strawberry cervix"**; visible upon colposcopic examination, characterized by punctate hemorrhagic lesions on the cervix.
*   **Complications**: May lead to pyosalpinx, endometritis, infertility, and premature birth or low birth weight in pregnant women.

**In Males:**
*   Often **asymptomatic** (serving as carriers).
*   When symptomatic, it presents as **nongonococcal urethritis (NGU)** with a scant, white, or clear urethral discharge.
*   **Complications**: Can occasionally lead to epididymitis or [[prostatitis]].

---

#### **Laboratory Diagnosis**

| Diagnostic Method | Description & Findings |
| :--- | :--- |
| **Specimen Collection** | Vaginal discharge, urethral discharge, prostatic secretions, or first-catch morning urine. |
| **[[Wet Mount]] Microscopy** | Direct saline mount demonstrates characteristic **jerky motility** of the trophozoites. |
| **Staining** | Permanent stains like Giemsa stain, Papanicolaou smear (Pap smear), and acridine orange fluorescent stain. |
| **Culture** | **Diamond's (TYM) medium** or Hollander's modification. Highly sensitive and considered the gold standard historically. Can also be cultivated in cell lines like the McCoy cell line. |
| **Antigen Detection** | Detection of specific parasitic antigens in secretions using [[Enzyme-Linked Immunosorbent Assay\|ELISA]] or Direct fluorescent antibody test (DFA). |
| **Molecular Methods** | **[[Molecular Diagnostics\|Polymerase chain reaction]] (PCR)** assays are the most sensitive and specific current methods for detecting parasitic DNA. |

---

#### **Comparison of Medically Important Trichomonads**

*Mnemonic to remember the habitat of the 3 Trichomonads:*
> **"TV is in the Vagina, Tenax in the Teeth, Hominis in the Hindgut."**

| Feature | *Trichomonas vaginalis* | *Trichomonas tenax* | *Pentatrichomonas hominis* |
| :--- | :--- | :--- | :--- |
| **Habitat** | Urogenital tract | Mouth (teeth/gums) | Large intestine (cecum/colon) |
| **Pathogenicity** | **Pathogenic** (causes STD) | Harmless commensal | Harmless commensal |
| **Undulating Membrane** | Extends to the **middle** of the body | Extends 2/3 down the body | Extends the **entire length** of the body |
| **Mode of Transmission** | Sexual contact | Kissing / shared utensils | Fecal-oral route |

---

#### **Treatment and Prevention**
*   **Drug of Choice**: Oral **[[Metronidazole]]** (usually a 2g single dose) or **[[Tinidazole]]**.
*   **Crucial Clinical Rule**: **Both (or all) sexual partners must be treated simultaneously** to prevent "ping-pong" reinfection, even if the partner is asymptomatic.
*   **Prevention**: Improved personal hygiene, avoidance of multiple sexual partners, and the use of barrier contraception (e.g., condoms). No vaccine is currently available.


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
