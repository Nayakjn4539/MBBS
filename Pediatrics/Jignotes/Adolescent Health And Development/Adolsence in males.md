---
status: pending
tags: []
subject: Pediatrics
topic: Adolescent Health And Development
up: 40
---

# Adolsence in males

### Phases of Adolescence
Adolescence is the transitional period from childhood to adulthood extending from 10 to 19 years of age. It is conventionally divided into three distinct phases:
*   Early adolescence: 10–13 years.
*   Middle adolescence: 14–16 years.
*   Late adolescence: 17–19 years.

### Physical Growth and Pubertal Changes
The onset of puberty is triggered by the activation of the Hypothalamic-pituitary-gonadal axis, leading to the pulsatile release of [[Gonadotropins]] ([[Luteinizing hormone]] and [[Follicle-stimulating hormone]]) and subsequent production of sex steroids like [[Testosterone]]. 

*   **First Sign:** The earliest physical change is Testicular enlargement (testicular volume reaching 4 mL or a length of 2.5 cm), which normally occurs between 9 and 14 years of age.
*   **Sequence of Changes:** Testicular growth is generally followed by the appearance of pubic hair ([[Pubarche]]) and the lengthening and widening of the Penis. 
*   **Spermarche:** The production of sperms begins during mid-adolescence.
*   **Voice Changes:** Laryngeal growth occurs under androgenic stimulus, manifesting as the cracking of the voice in mid-puberty; the deepening of the voice is complete by the end of puberty.
*   **[[Gynecomastia]]:** A mild, transient breast enlargement is observed in more than half of boys during early to mid-puberty and typically subsides spontaneously over several months.
*   **Growth Spurt:** The peak height velocity in males occurs during the later stages of puberty (SMR stages 4–5), which is considerably later than in females. Boys generally gain about 20–30 cm in height during this spurt. There is also an exuberant increase in Lean body mass, muscle mass, and total bone mass during this timeframe.

**Mnemonic for the Sequence of Male Puberty:** 
**T**wo **P**enguins **P**ass **S**wiftly
*   **T**esticular enlargement
*   **P**ubarche
*   **P**enile lengthening
*   **S**purt (Peak height velocity)

### Sexual Maturity Rating (Tanner Staging)
Genital and pubic hair development in males is classified into five progressive stages. Testicular size is objectively measured using a Prader orchidometer.

> [!warning] Diagram Alert
> tanner stages of male genital and pubic hair development

| Stage | Pubic Hair | Penis | Testes & Scrotum |
| :--- | :--- | :--- | :--- |
| **Stage 1** | Preadolescent; no androgen-sensitive sexual hair | Preadolescent size and proportion | Preadolescent (<3 mL volume, <2.5 cm length). |
| **Stage 2** | Scanty, slightly pigmented, downy hair primarily at the base of the penis | Slightly enlarged | Enlarged, reddened scrotum; altered skin texture (4 mL volume). |
| **Stage 3** | Darker, coarser, curlier hair spreading over the pubic junction | Increased length, some increase in circumference | Further enlargement of testes and scrotum (10 mL volume). |
| **Stage 4** | Coarse, abundant, and curly hair (less distribution than an adult) | Increased length and girth; development of the Glans penis | Further enlargement and distinct darkening of scrotal skin (16 mL volume). |
| **Stage 5** | Adult distribution spreading to the medial surface of the thighs | Adult size and shape | Adult size (>4.5 cm length, 25 mL volume). |

### Cognitive and Psychosocial Development
*   **Early Adolescence:** Characterized by concrete thinking, impulsivity, and a limited understanding of the future implications of current decisions. Boys typically form same-sex friendships, are intensely preoccupied with their changing bodies, and show curiosity about sexual anatomy.
*   **Middle Adolescence:** Marks the beginning of abstract reasoning and the emergence of emotional autonomy (detachment from the family). Acceptance by the peer group becomes of paramount importance. Conflicts over independence with parents peak, and sexual experimentation (such as masturbation) generally begins.
*   **Late Adolescence:** Abstract reasoning becomes fully established, leading to mature decision-making and career planning. Youth develop a more stable body image, consolidate their sexual identity, and begin to reestablish "adult" relationships with their parents.

### Nutritional Requirements
The rapid increase in linear growth, muscle mass, and expanding blood volume significantly elevates nutritional demands during adolescence.
*   **Calcium:** The recommended dietary allowance is 800 mg/day, which is critical for skeletal mass accretion. This can be achieved through adequate dairy intake (e.g., 500 mL of milk daily).
*   **Vitamin D:** The recommended intake is 600 IU/day to optimally support bone mineralization.
*   **Iron:** Requirements increase to 1–2 mg/day due to expanding blood volume and muscle tissue.

### Common Health Problems & Pathologies
*   **[[Precocious Puberty]]:** Defined as the onset of secondary sexual characteristics (testicular or penile enlargement) before 9 years of age in boys. Unlike in girls, central precocious puberty in boys is nearly always pathological and mandates a thorough evaluation for Central nervous system tumors (e.g., Hypothalamic hamartoma, glioma) or peripheral causes such as [[Congenital adrenal hyperplasia]] or Testicular tumors.
*   **[[Delayed Puberty]]:** Defined as the complete lack of pubertal changes by the age of 14 years. The most common etiology in males is Constitutional delay in growth and puberty, which is usually accompanied by a family history of delayed puberty and a significantly delayed bone age. Pathological causes must be ruled out, including Hypogonadotropic hypogonadism (e.g., [[Kallmann syndrome]]) and hypergonadotropic states (e.g., [[Klinefelter syndrome]]).
*   **Psychosocial and Behavioral Risks:** The transition phase makes adolescents highly vulnerable to Substance abuse (tobacco, alcohol, illicit drugs), violence, unintentional injuries, academic stress, and mental health issues such as Depression, anxiety, and [[Juvenile delinquency]].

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
