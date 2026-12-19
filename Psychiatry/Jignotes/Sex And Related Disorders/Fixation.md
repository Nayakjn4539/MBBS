---
status: pending
tags: []
subject: Psychiatry
topic: Sex And Related Disorders
up: 113
---

# Fixation

# Fixation in Psychosexual Development and Sexual Disorders

## Understanding Fixation
According to classic psychoanalytic theory developed by Sigmund Freud, human personality and sexuality evolve through a specific sequence of psychosexual stages. **Fixation** occurs when an individual becomes psychologically "stuck" in one of these early developmental phases. This developmental arrest prevents the individual from achieving mature psychological and sexual functioning, resulting in repetitive, infantile patterns of behavior. Fixations are theorized to be the root cause of various adult personality disorders, psychiatric illnesses, and sexual dysfunctions. 

***Mnemonic to remember Freud's Psychosexual Stages:*** 
**O**ld **A**ge **P**ensioners **L**ove **G**rapes 
(**O**ral, **A**nal, **P**hallic, **L**atency, **G**enital)

## Freud's Psychosexual Stages and Fixation Pathology
Each stage of psychosexual development features a major site of bodily gratification and a primary developmental task. Failure to properly resolve the conflicts of a specific stage leads to fixation and subsequent psychopathology.

| Psychosexual Phase | Age Range | Normal Developmental Focus | Pathology Resulting from Fixation |
| :--- | :--- | :--- | :--- |
| **Oral Phase** | Birth to 1.5 years | Major site of gratification is the oral region. <br> Divided into: <br> • *Oral erotic phase* (sucking) <br> • *Oral sadistic phase* (biting) | <br> • Dependent personality traits and disorder <br> • Alcohol and drug dependence <br> • Severe mood disorders <br> • Schizophrenia (associated with oral/pre-oral phases) |
| **Anal Phase** | 1.5 to 3 years | Major site of gratification is the anal and perianal area. <br> Major achievement is sphincter control (toilet training). <br> Divided into: <br> • *Anal erotic phase* (excretion) <br> • *Anal sadistic phase* (holding/letting go) | <br> • Obsessive-Compulsive Disorder (OCD) <br> • Obsessive-Compulsive (Anankastic) Personality Disorder |
| **Phallic (Oedipal) Phase** | 3 to 6 years | Major site of gratification is the genital area. <br> Characterized by the *Oedipus complex* (castration anxiety) in males and the *Electra complex* (penis envy) in females. | <br> • Sexual deviations (Paraphilias) <br> • Sexual dysfunctions <br> • Neurotic disorders |
| **Latency Phase** | 6 years to puberty | A stage of relative sexual quiescence. <br> Sexual drive is channeled into socially appropriate goals (school, sports, friendships). <br> Formation of the super-ego. | <br> • Neurotic disorders |
| **Genital Phase** | Puberty onwards | Adult sexuality develops along with the capacity for true intimacy. <br> True self-identity and independence from parents develop. | <br> • Neurotic disorders |

## Fixation in the Context of Sexual and Paraphilic Disorders
In the realm of sexual disorders, the concept of fixation is primarily used to explain the etiology of paraphilias and specific sexual dysfunctions.

**Paraphilic Disorders**
Psychoanalysts generally theorize that paraphilic disorders (such as exhibitionism, voyeurism, fetishism, and pedophilia) represent a regression to or a fixation at an earlier level of psychosexual development. Because the individual is developmentally arrested, they exhibit a repetitive pattern of sexual behavior that is not mature in its application or expression. The paraphilic act essentially repeats an infantile sexual habit or serves as a defense mechanism to cope with the anxiety of mature, genital-stage sexuality.

**Hypoactive Sexual Desire Disorder**
Fixation also plays a theoretical role in sexual dysfunctions characterized by a lack of libido. Sigmund Freud conceptualized low sexual desire as the result of an inhibition or fixation during the *phallic* stage of psychosexual development, stemming from unresolved oedipal conflicts. 
*   *Vagina Dentata:* Freud theorized that men fixated at the phallic stage may develop an intense, unconscious fear of the vagina. They may unconsciously believe that the vagina has teeth (*vagina dentata*), which triggers profound castration anxiety and leads to the total avoidance of sexual contact and a suppression of sexual desire.

**Historical Perspective on Homosexuality**
Historically, early psychoanalytic theories (including Freud's theory of psychic immaturity) viewed adult homosexuality as a developmental arrest or fixation. Freud posited that all humans have constitutional childhood bisexuality, and he hypothesized that homosexuality represented a fixation on the path toward mature heterosexuality. *Note: This is an outdated historical construct; modern psychiatric consensus strictly maintains that homosexuality is a normal variant of human sexuality and is not classified as a mental disorder or pathological fixation.*

## Fixation in Other Psychiatric Syndromes
The concept of psychosexual fixation extends beyond sexual disorders and is used to explain the psychodynamic origins of several other major psychiatric conditions:

*   **Substance Use and Alcohol Use Disorders:** Classic psychoanalytic theory hypothesizes that some individuals with alcohol use disorders became fixated at the *oral stage* of development. They subconsciously use alcohol to relieve their frustrations by taking the comforting substance by mouth, mimicking infantile oral gratification.
*   **Depression:** Psychodynamic theories postulate that depression can stem from a fixation in the *oral sadistic phase* of development, which is triggered later in life by the loss of a libidinal object and the introjection of that lost object.
*   **Obsessive-Compulsive (Anankastic) Personality Disorder:** This inflexible, perfectionistic personality organization is believed to result from a fixation at the *anal sadistic phase*. Individuals with this fixation heavily employ *reaction formation* as an ego defense mechanism to manage their unconscious impulses.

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
