"""Überarbeitete Übungen (Nachtrag 3: keine trivialen Aufgaben, gleich lange glaubhafte Optionen)."""
import lib
from lib import sc,mc,tf,match
O={}
def reg(x): O[x['id']]=x
def S(i,q,o,**k): reg(sc(i,q,o,**k))
def M(i,q,o,**k): reg(mc(i,q,o,**k))
S('k1-start-napoleon','Was änderte sich 1806 für die Deutschen? ‖ What changed for Germans in 1806?',[
 ('Es gab keinen Kaiser des Reiches mehr, die Länder blieben einzeln bestehen. ‖ There was no emperor of the empire any more; the countries remained separate.',True,'Franz II. legte die Krone nieder, einen gemeinsamen Staat gab es nicht mehr. ‖ Francis II gave up the crown; there was no shared state any more.'),
 ('Napoleon vereinte alle deutschen Länder zu einem Staat unter seiner Krone. ‖ Napoleon united all German lands into one state under his crown.',False,'Er baute den Rheinbund, aber keinen einheitlichen Staat. ‖ He built the Confederation of the Rhine, but not a single state.'),
 ('Österreich wurde zum Kaiserreich aller deutschen Länder erklärt. ‖ Austria was declared the empire of all German lands.',False,'Österreich wurde ein eigenes Kaisertum, nicht das aller Deutschen. ‖ Austria became an empire of its own, not of all Germans.'),
 ('Preußen übernahm die Führung eines neuen deutschen Reiches. ‖ Prussia took over the lead of a new German empire.',False,'Ein Reich unter Preußen kam erst 1871. ‖ An empire under Prussia only came in 1871.')])
S('k1-wk-ziel','Was wollten die Fürsten auf dem Wiener Kongress vor allem? ‖ What did the princes mainly want at the Congress of Vienna?',[
 ('Die alte Ordnung der Fürsten sichern und neue Kriege verhindern ‖ secure the princes\' old order and prevent new wars',True,'Nach den Kriegen sollte Europa stabil werden. ‖ After the wars Europe was to become stable.'),
 ('Die Ideen der Französischen Revolution in Europa verbreiten ‖ spread the ideas of the French Revolution across Europe',False,'Die Fürsten wollten diese Ideen gerade zurückdrängen. ‖ The princes wanted to push these ideas back.'),
 ('Europa nach Sprachen und Völkern neu in Staaten aufteilen ‖ divide Europe into states by language and peoples',False,'Nationen spielten für sie keine Rolle. ‖ Nations played no role for them.'),
 ('Ein Bündnis der Völker mit gewählten Vertretern gründen ‖ found an alliance of peoples with elected representatives',False,'Es tagten Fürsten und Minister, keine Gewählten. ‖ Princes and ministers met, not elected delegates.')],hint='Die drei Ideen der Fürsten helfen. ‖ The three ideas of the princes help.')
reg(tf('k1-wk-bund','Der Deutsche Bund war ein Staat mit einer eigenen Regierung, die für alle Deutschen sprach. ‖ The German Confederation was a state with a government of its own that spoke for all Germans.',False,'Er war ein loser Bund; es gab nur die Gesandten der Fürsten in Frankfurt. ‖ It was a loose union; there were only the envoys of the princes in Frankfurt.'))
reg(match('k1-wk-ideen','Ordne jede Idee ihrer Bedeutung zu. ‖ Match each idea with its meaning.',[
 ('Legitimität ‖ Legitimacy','Die alten Herrscher bekommen ihre Throne zurück. ‖ The old rulers get their thrones back.'),('Gleichgewicht ‖ Balance','Keine Macht soll zu stark werden. ‖ No power may grow too strong.'),('Solidarität der Fürsten ‖ Solidarity of the princes','Fürsten helfen sich gegen Aufstände. ‖ Princes help each other against uprisings.')],'Alle drei dienen der Ruhe und der alten Ordnung. ‖ All three serve calm and the old order.',['Jedes Volk bekommt einen eigenen Staat. ‖ Every people gets a state of its own.']))
S('k1-nb-nation','Was meinten die Nationalen mit „Nation“? ‖ What did the nationalists mean by "nation"?',[
 ('Menschen, die sich durch Sprache, Geschichte und Kultur verbunden fühlen ‖ people who feel connected by language, history and culture',True,'Das Gefühl der Zusammengehörigkeit zählte, nicht der Herrscher. ‖ The feeling of belonging together counted, not the ruler.'),
 ('Menschen, die im Gebiet desselben Fürsten leben und ihm dienen ‖ people living in the area of the same prince and serving him',False,'Das beschreibt ein Fürstentum, nicht die Nation. ‖ That describes a principality, not a nation.'),
 ('Menschen, die dieselbe Religion haben und gemeinsam beten ‖ people who share a religion and pray together',False,'In Deutschland gab es Katholiken und Protestanten in einer Nation. ‖ In Germany there were Catholics and Protestants in one nation.'),
 ('Menschen, die hinter festen Grenzen und Zollstellen wohnen ‖ people living behind fixed borders and customs posts',False,'Grenzen allein machten keine Nation. ‖ Borders alone did not make a nation.')])
M('k1-nb-zeichen','Was gehörte zur frühen Nationalbewegung? ‖ What was part of the early national movement?',[
 ('Burschenschaften an den Universitäten ‖ fraternities at the universities',True,'Studenten gründeten sie 1815 in Jena. ‖ Students founded them in Jena in 1815.'),
 ('Die Farben Schwarz, Rot und Gold ‖ the colours black, red and gold',True,'Sie wurden das Zeichen der Bewegung. ‖ They became the sign of the movement.'),
 ('Ein gewähltes gesamtdeutsches Parlament ‖ an elected all-German parliament',False,'Ein solches Parlament gab es erst 1848. ‖ Such a parliament only existed in 1848.'),
 ('Die Förderung durch den Deutschen Bund ‖ support by the German Confederation',False,'Der Bund verbot die Burschenschaften. ‖ The confederation banned the fraternities.')])
reg(tf('k1-nb-unten','Der Deutsche Bund förderte die Nationalbewegung nach 1815, weil sie die Macht der Fürsten stärkte. ‖ After 1815 the German Confederation supported the national movement because it strengthened the princes\' power.',False,'Die Fürsten sahen in ihr eine Gefahr für ihre Länder. ‖ The princes saw a danger to their countries in it.'))
S('k1-ln-fuersten','Warum waren die meisten Fürsten gegen beide Bewegungen? ‖ Why were most princes against both movements?',[
 ('Eine Verfassung begrenzt ihre Macht, ein Nationalstaat würde ihre Länder auflösen. ‖ A constitution limits their power; a nation state would dissolve their countries.',True,'Beide Forderungen bedrohten ihre Herrschaft. ‖ Both demands threatened their rule.'),
 ('Beide Ideen galten als fremd, weil sie aus dem Frankreich Napoleons kamen. ‖ Both ideas counted as foreign because they came from Napoleon\'s France.',False,'Das war ein Vorwand, der Kern war die Macht. ‖ That was a pretext; the core was power.'),
 ('Beide Gruppen forderten, dass alle Fürsten sofort abdanken sollten. ‖ Both groups demanded that all princes abdicate at once.',False,'Die meisten wollten Monarchen behalten, aber mit Grenzen. ‖ Most wanted to keep monarchs, but with limits.'),
 ('Beide Gruppen verlangten höhere Steuern für Adel und Kirche. ‖ Both groups demanded higher taxes on nobles and the Church.',False,'Darum ging es in diesen Forderungen nicht. ‖ These demands were not about that.')])
M('k1-ln-liberal','Was forderten Liberale? ‖ What did liberals demand?',[
 ('Pressefreiheit ‖ freedom of the press',True,'Eine Kernforderung gegen die Zensur. ‖ A core demand against censorship.'),
 ('Ein Parlament mit Mitsprache ‖ a parliament with a say',True,'Es sollte die Macht des Fürsten begrenzen. ‖ It was to limit the prince\'s power.'),
 ('Einen gemeinsamen Staat aller Deutschen ‖ one shared state for all Germans',False,'Das ist die nationale Forderung. ‖ That is the national demand.'),
 ('Höhere Löhne durch Gewerkschaften ‖ higher wages through trade unions',False,'Das gehört zur Sozialen Frage, nicht zum Liberalismus der Zeit. ‖ That belongs to the social question, not to the liberalism of the time.')])
S('k1-ln-einheit','Ein Mann fordert: Alle Deutschen sollen in einem Staat leben, der König soll aber allein regieren. Was fordert er? ‖ A man demands: all Germans should live in one state, but the king should rule alone. What is he demanding?',[
 ('Einheit ohne Freiheit: ein Nationaler, aber kein Liberaler ‖ unity without freedom: a nationalist but not a liberal',True,'Er will den gemeinsamen Staat, aber keine Grenzen für den König. ‖ He wants the shared state but no limits for the king.'),
 ('Freiheit ohne Einheit: ein Liberaler, aber kein Nationaler ‖ freedom without unity: a liberal but not a nationalist',False,'Er will gerade keine Begrenzung der Macht. ‖ He wants no limit on power.'),
 ('Einheit und Freiheit: ein Nationaler und ein Liberaler ‖ unity and freedom: a nationalist and a liberal',False,'Freiheit fehlt in seiner Forderung. ‖ Freedom is missing from his demand.'),
 ('Weder Einheit noch Freiheit: er stützt die Restauration ‖ neither unity nor freedom: he supports the Restoration',False,'Er will ja einen gemeinsamen Staat. ‖ He does want a shared state.')])
S('k1-re-wort','Was heißt „Restauration“ in der Politik nach 1815? ‖ What does "Restoration" mean in politics after 1815?',[
 ('Die frühere Ordnung der Fürsten bewahren und Neues verhindern ‖ keep the earlier order of the princes and prevent new things',True,'Das war Metternichs Ziel. ‖ That was Metternich\'s aim.'),
 ('Eine neue Verfassung mit Rechten für Bürger einführen ‖ introduce a new constitution with rights for citizens',False,'Das wollten die Liberalen. ‖ That is what liberals wanted.'),
 ('Die Länder Deutschlands zu einem Staat zusammenführen ‖ unite the countries of Germany into one state',False,'Das wollten die Nationalen. ‖ That is what nationalists wanted.'),
 ('Die Macht des Königs durch Wahlen begrenzen ‖ limit the king\'s power by elections',False,'Das wäre eine konstitutionelle Monarchie. ‖ That would be a constitutional monarchy.')])
reg(tf('k1-re-ende','Die Karlsbader Beschlüsse galten nur in Österreich. ‖ The Carlsbad Decrees applied only in Austria.',False,'Der Deutsche Bund setzte sie in allen Mitgliedsstaaten durch. ‖ The German Confederation enforced them in all member states.'))
S('k1-hf-quelle','Das „Lied der Deutschen“ entstand 1841. Wie nutzt du es für das Hambacher Fest von 1832? ‖ The "Song of the Germans" dates from 1841. How do you use it for the Hambach Festival of 1832?',[
 ('Als spätere Quelle: Sie zeigt, wofür die Bewegung stand, belegt das Fest aber nicht. ‖ As a later source: it shows what the movement stood for but does not prove the festival.',True,'Beachte das Entstehungsjahr. ‖ Note the year of origin.'),
 ('Als Augenzeugenbericht, weil das Lied schon in Hambach gesungen wurde. ‖ As an eyewitness account because the song was already sung in Hambach.',False,'Es wurde erst neun Jahre später geschrieben. ‖ It was written nine years later.'),
 ('Als Gesetzestext, der nach dem Fest die Grundrechte festlegte. ‖ As a legal text that set the basic rights after the festival.',False,'Ein Lied ist kein Gesetz. ‖ A song is not a law.'),
 ('Als Rede, die Wirth in Hambach selbst gehalten hat. ‖ As a speech that Wirth himself gave in Hambach.',False,'Es stammt von Hoffmann von Fallersleben. ‖ It is by Hoffmann von Fallersleben.')])
M('k1-hf-forderung','Was forderten Redner in Hambach? ‖ What did speakers demand in Hambach?',[
 ('Pressefreiheit ‖ freedom of the press',True,'Zeitungen waren zensiert. ‖ Newspapers were censored.'),('Ein einiges Deutschland ‖ a united Germany',True,'Die nationale Forderung. ‖ The national demand.'),('Volkssouveränität ‖ popular sovereignty',True,'Die Macht sollte vom Volk ausgehen. ‖ Power was to come from the people.'),
 ('Eine deutsche Krone für den preußischen König ‖ a German crown for the Prussian king',False,'Das war nicht ihr Ziel; sie wollten das Volk beteiligen. ‖ That was not their aim; they wanted the people involved.')])
reg(tf('k1-hf-folge','Nach dem Hambacher Fest lockerte der Deutsche Bund die Zensur, um die Lage zu beruhigen. ‖ After the Hambach Festival the German Confederation relaxed censorship to calm the situation.',False,'Er verschärfte Verbote von Vereinen und Versammlungen. ‖ It tightened bans on clubs and meetings.'))
S('k1-hf-urteil','Urteil zur Leitfrage: Wer setzte sich bis 1832 durch? ‖ Judgement on the key question: who won out up to 1832?',[
 ('Die Ordnung der Fürsten: Sie behielten die Macht, die Wünsche blieben unerfüllt. ‖ The princes\' order: they kept power while the wishes stayed unmet.',True,'Die Waage zeigt Wünsche, keine Erfolge. ‖ The scales show wishes, no successes.'),
 ('Die Freiheit: Der Bund erlaubte nun Zeitungen und Versammlungen. ‖ Freedom: the confederation now allowed newspapers and meetings.',False,'Er verbot sie schärfer. ‖ It banned them more strictly.'),
 ('Die Einheit: Der Bund wurde zu einem gemeinsamen Staat. ‖ Unity: the confederation became one shared state.',False,'Es blieben 39 Staaten. ‖ There remained 39 states.'),
 ('Das Volk: Die Fürsten gaben nach der Demonstration nach. ‖ The people: the princes gave way after the demonstration.',False,'Sie antworteten mit Verfolgung. ‖ They answered with persecution.')],hint='Denke an die Waage. ‖ Think of the scales.')
# Kapitel 2
S('k2-start-anlass','Was ist der **Anlass** einer Revolution? ‖ What is the **trigger** of a revolution?',[
 ('Das Ereignis, das den Aufstand unmittelbar auslöst ‖ the event that directly sets off the uprising',True,'Der Anlass ist der Funke. ‖ The trigger is the spark.'),
 ('Die tieferen Gründe, die lange vorher entstanden sind ‖ the deeper reasons that arose long before',False,'Das sind die Ursachen. ‖ Those are the causes.'),
 ('Die Veränderungen, die nach dem Aufstand bleiben ‖ the changes that remain after the uprising',False,'Das sind die Folgen. ‖ Those are the consequences.'),
 ('Die Menschen, die den Aufstand anführen und planen ‖ the people who lead and plan the uprising',False,'Anführer sind keine Kategorie von Ursache, Anlass, Folge. ‖ Leaders are not a category of cause, trigger, consequence.')])
M('k2-rv-forderung','Welche Forderungen gehörten zu den Märzforderungen? ‖ Which demands were among the March demands?',[
 ('Pressefreiheit ‖ freedom of the press',True,'Eine Kernforderung. ‖ A core demand.'),('Versammlungsfreiheit ‖ freedom of assembly',True,'Die Verbote sollten enden. ‖ The bans were to end.'),('Ein deutsches Parlament ‖ a German parliament',True,'Es sollte die Einheit schaffen. ‖ It was to create unity.'),
 ('Wahlrecht für Männer und Frauen ‖ the vote for men and women',False,'Frauen blieben 1848 ausgeschlossen. ‖ Women remained excluded in 1848.')])
reg(tf('k2-rv-fuersten','Im März 1848 setzte der König von Preußen das Militär durch und verhinderte jede Veränderung. ‖ In March 1848 the king of Prussia used the military and prevented any change.',False,'Nach den Barrikadenkämpfen machte er Zugeständnisse und ernannte liberale Minister. ‖ After the barricade fighting he made concessions and appointed liberal ministers.'))
S('k2-rv-jahr','Warum breitete sich der Aufstand von Paris so schnell in Deutschland aus? ‖ Why did the uprising spread from Paris to Germany so quickly?',[
 ('Die Nachricht traf auf lange aufgestaute Unzufriedenheit. ‖ The news met long-built-up discontent.',True,'Ursachen und Anlass wirkten zusammen. ‖ Causes and trigger worked together.'),
 ('Napoleon rief die Deutschen zum Aufstand gegen ihre Fürsten auf. ‖ Napoleon called on Germans to rise against their princes.',False,'Napoleon war längst gestorben. ‖ Napoleon had long been dead.'),
 ('Der Deutsche Bund hatte selbst Wahlen für ein Parlament angekündigt. ‖ The German Confederation itself had announced elections for a parliament.',False,'Der Bund bremste solche Pläne. ‖ The confederation blocked such plans.'),
 ('Die Fürsten hatten kurz zuvor die Zensur abgeschafft. ‖ The princes had just abolished censorship.',False,'Die Zensur galt bis zur Revolution. ‖ Censorship applied until the revolution.')])
S('k2-pk-klein','Was meint „kleindeutsch“? ‖ What does "small German" mean?',[
 ('Ein Reich ohne Österreich, mit dem preußischen König als Kaiser ‖ an empire without Austria, with the Prussian king as emperor',True,'So kam es später. ‖ That is how it later came about.'),
 ('Ein Reich nur aus den kleineren Staaten, ohne Preußen und Bayern ‖ an empire of only the smaller states, without Prussia and Bavaria',False,'Es geht um Österreich, nicht um die Größe. ‖ It is about Austria, not size.'),
 ('Ein Reich mit allen Gebieten der Habsburger, auch Ungarn ‖ an empire with all Habsburg lands, including Hungary',False,'Das wäre „Großösterreich“ und war nicht vorgesehen. ‖ That would be "Greater Austria" and was not planned.'),
 ('Ein Reich ohne Preußen, geführt von Österreich ‖ an empire without Prussia, led by Austria',False,'Preußen war der Kern. ‖ Prussia was the core.')])
M('k2-pk-grundrechte','Welche Rechte standen in den Grundrechten von 1848? ‖ Which rights were in the basic rights of 1848?',[
 ('Gleichheit vor dem Gesetz ‖ equality before the law',True,'Alle sollten gleich behandelt werden. ‖ All were to be treated equally.'),('Pressefreiheit ‖ freedom of the press',True,'Die Zensur sollte enden. ‖ Censorship was to end.'),('Religionsfreiheit ‖ freedom of religion',True,'Jeder darf glauben, was er will. ‖ Everyone may believe what they want.'),
 ('Wahlrecht für Frauen ‖ the vote for women',False,'Das stand nicht darin. ‖ That was not in it.')])
reg(tf('k2-pk-wahl','In der Paulskirche saßen vor allem gebildete Bürger, kaum Arbeiter und Handwerker. ‖ St Paul\'s Church was filled mostly with educated citizens, hardly any workers or craftsmen.',True,'Beamte, Professoren, Juristen und Kaufleute überwogen. ‖ Officials, professors, lawyers and merchants predominated.'))
M('k2-sc-gruende','Welche Gründe gehören zum Scheitern? ‖ Which reasons belong to the failure?',[
 ('Das Parlament hatte kein eigenes Heer. ‖ The parliament had no army of its own.',True,'Ohne Soldaten konnte es nichts erzwingen. ‖ Without soldiers it could enforce nothing.'),('Die Fürsten behielten Heer und Verwaltung. ‖ The princes kept army and administration.',True,'Damit konnten sie zurückschlagen. ‖ With that they could strike back.'),('Der Streit um Österreich kostete viel Zeit. ‖ The dispute over Austria cost much time.',True,'Die Revolution verlor Schwung. ‖ The revolution lost momentum.'),
 ('Frankreich besiegte die Revolution militärisch. ‖ France defeated the revolution militarily.',False,'Preußische und andere deutsche Truppen schlugen sie nieder. ‖ Prussian and other German troops put it down.')])
S('k2-sc-krone','Warum lehnte der preußische König die Kaiserkrone ab? ‖ Why did the Prussian king refuse the imperial crown?',[
 ('Er wollte keine Krone aus der Hand eines Parlaments, sondern von den Fürsten. ‖ He did not want a crown from a parliament but from the princes.',True,'Er hielt seine Herrschaft für ein Recht von Gott und Fürsten. ‖ He saw his rule as a right from God and princes.'),
 ('Er fürchtete einen Krieg mit Frankreich, wenn er die Krone nahm. ‖ He feared a war with France if he took the crown.',False,'Der Grund war seine Haltung zur Macht. ‖ The reason was his view of power.'),
 ('Er war schon Kaiser von Österreich und wollte nicht teilen. ‖ He was already emperor of Austria and did not want to share.',False,'Er war König von Preußen. ‖ He was king of Prussia.'),
 ('Das Parlament verlangte, dass er auf Preußen verzichtete. ‖ The parliament demanded that he give up Prussia.',False,'Davon stand nichts im Angebot. ‖ Nothing of this was in the offer.')])
S('k2-sc-urteil','Urteil zur Leitfrage: Was passt zur Waage von 1849? ‖ Judgement on the key question: what fits the scales of 1849?',[
 ('Beides blieb auf dem Papier: kein Reich, Grundrechte nicht in Kraft. ‖ Both stayed on paper: no empire, basic rights not in force.',True,'Die Revolution scheiterte an fehlender Macht. ‖ The revolution failed for lack of power.'),
 ('Die Einheit gelang, nur die Freiheit blieb aus. ‖ Unity succeeded, only freedom was missing.',False,'Es entstand kein gemeinsamer Staat. ‖ No shared state arose.'),
 ('Die Freiheit gelang, nur die Einheit blieb aus. ‖ Freedom succeeded, only unity was missing.',False,'Die Grundrechte traten nicht in Kraft. ‖ The basic rights did not take effect.'),
 ('Beides gelang, aber nur in Preußen. ‖ Both succeeded, but only in Prussia.',False,'In Preußen setzte der König eine Verfassung von oben durch. ‖ In Prussia the king imposed a constitution from above.')])
# Kapitel 3
S('k3-start-monarchie','Was kennzeichnet eine konstitutionelle Monarchie? ‖ What marks a constitutional monarchy?',[
 ('Ein König regiert, aber eine Verfassung begrenzt seine Macht. ‖ A king rules, but a constitution limits his power.',True,'So war es 1791 in Frankreich. ‖ That is how it was in France in 1791.'),
 ('Der König regiert allein, das Parlament darf nur beraten. ‖ The king rules alone; parliament may only advise.',False,'Das beschreibt den Absolutismus. ‖ That describes absolutism.'),
 ('Ein gewählter Präsident führt den Staat mit dem Parlament. ‖ An elected president leads the state with parliament.',False,'Das ist eine Republik. ‖ That is a republic.'),
 ('Der Adel wählt den König und kontrolliert ihn. ‖ The nobles elect the king and control him.',False,'Das wäre eine Wahlmonarchie. ‖ That would be an elective monarchy.')])
S('k3-rg-von-oben','Was bedeutet „Einheit von oben“? ‖ What does "unity from above" mean?',[
 ('Fürsten und Kriege schufen das Reich, ein Parlament entschied nicht. ‖ Princes and wars created the empire; a parliament did not decide.',True,'Anders als 1848 entschied kein gewähltes Parlament. ‖ Unlike 1848, no elected parliament decided.'),
 ('Ein gewähltes Parlament rief den Kaiser aus. ‖ An elected parliament proclaimed the emperor.',False,'Die Fürsten riefen ihn aus. ‖ The princes proclaimed him.'),
 ('Die Bürger erkämpften das Reich in einer Revolution. ‖ The citizens won the empire in a revolution.',False,'Das war 1848, und es scheiterte. ‖ That was 1848, and it failed.'),
 ('Österreich und Preußen gründeten es gemeinsam. ‖ Austria and Prussia founded it together.',False,'Österreich wurde 1866 besiegt und blieb draußen. ‖ Austria was beaten in 1866 and stayed outside.')])
reg(tf('k3-rg-oesterreich','Nach 1866 gehörte Österreich zum Norddeutschen Bund. ‖ After 1866 Austria belonged to the North German Confederation.',False,'Österreich schied aus Deutschland aus. ‖ Austria left Germany.'))
S('k3-rg-bild','Was verrät das Gemälde von Anton von Werner über die Reichsgründung? ‖ What does Anton von Werner\'s painting reveal about the founding of the empire?',[
 ('Es zeigt die Sicht der Fürsten und Offiziere, das Volk fehlt. ‖ It shows the view of princes and officers; the people are missing.',True,'Es ist inszeniert und zeigt nur Fürsten und Offiziere. ‖ It is staged and shows only princes and officers.'),
 ('Es zeigt den Tag genau so, wie ein Foto ihn festgehalten hätte. ‖ It shows the day exactly as a photograph would have caught it.',False,'Es wurde Jahre später gemalt und angepasst. ‖ It was painted years later and altered.'),
 ('Es zeigt, dass der Reichstag den Kaiser gewählt hat. ‖ It shows that the Reichstag elected the emperor.',False,'Es gab keine Wahl, und keine Abgeordneten sind zu sehen. ‖ There was no election and no delegates are shown.'),
 ('Es zeigt, wie das Volk in Versailles den Kaiser feierte. ‖ It shows how the people celebrated the emperor in Versailles.',False,'Das Volk ist nicht dabei. ‖ The people are not there.')],hint='Frage: Wer ist auf dem Bild, wer fehlt? ‖ Ask: who is in the picture, who is missing?')
S('k3-vf-kanzler','Wem war der Reichskanzler verantwortlich? ‖ To whom was the chancellor answerable?',[
 ('Nur dem Kaiser, der ihn ernannte und entließ ‖ only the emperor, who appointed and dismissed him',True,'Der Reichstag konnte ihn nicht absetzen. ‖ The Reichstag could not remove him.'),
 ('Dem Reichstag, der ihn mit Mehrheit wählte ‖ the Reichstag, which elected him by majority',False,'Der Kanzler wurde nicht gewählt. ‖ The chancellor was not elected.'),
 ('Dem Bundesrat, in dem die Fürsten saßen ‖ the Federal Council, where the princes sat',False,'Der Bundesrat war nicht sein Dienstherr. ‖ The Federal Council was not his superior.'),
 ('Den Wählern in einer Direktwahl ‖ the voters in a direct election',False,'Es gab keine Kanzlerwahl. ‖ There was no election of the chancellor.')])
reg(tf('k3-vf-wahl','Der Reichstag konnte den Reichskanzler durch ein Misstrauensvotum absetzen. ‖ The Reichstag could remove the chancellor by a vote of no confidence.',False,'Das konnte nur der Kaiser. ‖ Only the emperor could do that.'))
M('k3-vf-vergleich','Was war 1871 anders als 1791 in Frankreich? ‖ What was different in 1871 compared with France in 1791?',[
 ('Mehr Männer durften wählen. ‖ More men could vote.',True,'Alle Männer ab 25 statt nur Steuerzahler. ‖ All men from 25 instead of only taxpayers.'),('Der Kaiser führte das Heer, der Reichstag hatte kaum Einfluss. ‖ The emperor commanded the army; the Reichstag had little influence.',True,'Das Militär stand außerhalb der Kontrolle. ‖ The military was outside control.'),
 ('Der Reichstag wählte den Kaiser. ‖ The Reichstag elected the emperor.',False,'Der Kaiser war König von Preußen durch Erbfolge. ‖ The emperor was king of Prussia by inheritance.'),('Die Regierung hing von der Mehrheit im Parlament ab. ‖ The government depended on a majority in parliament.',False,'Sie hing vom Kaiser ab. ‖ It depended on the emperor.')])
S('k3-om-koepenick','Was zeigt der Fall des Hauptmanns von Köpenick? ‖ What does the case of the Captain of Köpenick show?',[
 ('Viele gehorchten einer Uniform, ohne den Befehl zu prüfen. ‖ Many obeyed a uniform without checking the order.',True,'Das war der Kern des Obrigkeitsstaats. ‖ That was the core of the authoritarian state.'),
 ('Die Armee hatte kaum Soldaten und konnte sich nicht wehren. ‖ The army had hardly any soldiers and could not defend itself.',False,'Es ging um Gehorsam, nicht um Stärke. ‖ It was about obedience, not strength.'),
 ('Der Bürgermeister war bestechlich und half Voigt dabei. ‖ The mayor was corrupt and helped Voigt.',False,'Er wurde verhaftet. ‖ He was arrested.'),
 ('Die Bürger lehnten das Militär ab und folgten ihm deshalb. ‖ The citizens rejected the military and so followed him.',False,'Gerade der Respekt vor dem Militär machte es möglich. ‖ It was precisely respect for the military that made it possible.')])
M('k3-om-beispiele','Welche Dinge zeigen Militarismus im Kaiserreich? ‖ Which things show militarism in the empire?',[
 ('Ansehen für Reserveoffiziere ‖ high standing for reserve officers',True,'Der Offiziersrang war ein Statussymbol. ‖ Officer rank was a status symbol.'),('Sedantag-Feiern ‖ Sedan Day celebrations',True,'Der Sieg über Frankreich wurde gefeiert. ‖ The victory over France was celebrated.'),('Flottenbau ‖ building a navy',True,'Macht sollte sichtbar werden. ‖ Power was to be made visible.'),
 ('Ein Heer, das dem Reichstag unterstellt war ‖ an army placed under the Reichstag',False,'Der Kaiser führte das Heer. ‖ The emperor commanded the army.')])
reg(tf('k3-om-voigt','Nach dem Vorfall wurde Wilhelm Voigt in der Bevölkerung verachtet, weil er das Militär beleidigt hatte. ‖ After the incident Wilhelm Voigt was despised by the public for insulting the military.',False,'Viele lachten und fanden ihn sympathisch; der Kaiser begnadigte ihn. ‖ Many laughed and liked him; the emperor pardoned him.'))
S('k3-sp-ziel','Warum führte Bismarck Sozialversicherungen ein? ‖ Why did Bismarck introduce social insurance?',[
 ('Er wollte Arbeiter an den Staat binden und der SPD Wähler abnehmen. ‖ He wanted to bind workers to the state and take voters from the SPD.',True,'Er verband Hilfe mit Verbot. ‖ He combined help with a ban.'),
 ('Der Reichstag zwang ihn dazu, weil die SPD die Mehrheit hatte. ‖ The Reichstag forced him because the SPD had a majority.',False,'Die SPD war weit von einer Mehrheit entfernt. ‖ The SPD was far from a majority.'),
 ('Die Fabrikanten hatten die Versicherung selbst verlangt. ‖ The factory owners had demanded the insurance themselves.',False,'Die Initiative ging von Bismarck aus. ‖ The initiative came from Bismarck.'),
 ('Er wollte damit das Sozialistengesetz überflüssig machen. ‖ He wanted to make the Anti-Socialist Law unnecessary.',False,'Beides lief zugleich. ‖ Both ran side by side.')])
reg(tf('k3-sp-ende','Nach dem Sozialistengesetz von 1878 sank die Zahl der SPD-Wähler bis 1890 deutlich. ‖ After the Anti-Socialist Law of 1878 the number of SPD voters fell clearly until 1890.',False,'Die Zahl der Wähler stieg trotz Verbots. ‖ The number of voters rose despite the ban.'))
S('k3-sp-urteil','Urteil zur Leitfrage: Wie viel Freiheit gab es im Kaiserreich? ‖ Judgement on the key question: how much freedom was there in the empire?',[
 ('Einheit und Reichstag ja, aber wenig Freiheit wegen Zensur und Verboten ‖ unity and a Reichstag yes, but little freedom because of censorship and bans',True,'Die Waage hängt zur Einheit. ‖ The scales tip towards unity.'),
 ('Volle Freiheit, weil der Reichstag das Heer kontrollierte ‖ full freedom because the Reichstag controlled the army',False,'Der Kaiser führte das Heer. ‖ The emperor commanded the army.'),
 ('Mehr Freiheit als 1849, weil die Grundrechte galten ‖ more freedom than in 1849 because the basic rights applied',False,'Die Grundrechte der Paulskirche galten nie. ‖ The basic rights of St Paul\'s never applied.'),
 ('Keine Einheit, weil die Einzelstaaten selbstständig blieben ‖ no unity because the member states stayed independent',False,'Das Reich war ein einheitlicher Bundesstaat. ‖ The empire was a unified federal state.')])
lib.OVR.update(O)
