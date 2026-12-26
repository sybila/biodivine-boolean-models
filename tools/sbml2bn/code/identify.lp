


%=============================================================================
                %****************************************************
                % Data about the system : nodes + pkn + binarized observations
                % in knowledge file (generated automatically) :
                ****************************************************%

% pkn(parent, child, value)
% child is denoted by x
%  1  encodes positive interaction
% -1  encodes negative interaction

% possibleClause(identifier, nodeID, inputValue (1 : activation ; -1 : inhibition))
% they repesent the possible conjunctions that could be suffisient to activate x
% possibleClause(identifier, nodeID, inputValue (1 : activation ; -1 : inhibition))
% they can be associated together with a disjunction, which would genereate a DNF

% obsBinarized(T, N, V)
% binarized value V of the node N at timestep T.
% V can be -1 (represent 0) or 1


%=============================================================================
                    %********************
                    % helper predicates :
                    *********************%
% parents of x : pkn(parent, x, value)
nodeID(X) :- pkn(X, _, _).

possibleClauseID(C) :- possibleClause(C, _, _).

time(T) :- obsBinarized(T, _, _).


% number of time predicate
nbtime(NbT) :- NbT=#count {time(T) : time(T) }.

%=============================================================================
                    %*****************************
                    % generate the search space :
                    *****************************%

% in the knowledge file, their is the following rule : 1{ clauseID(0.. <maxNbPossibleClause> ) }.
% which indicate that only some clauseID will work. (at least 1).
% dependind the chosen cubes ID chosen by the rule in the knowledge file,
% we generate the clauses that correspond to these combinations.
% clause are input combination that ASP proposes as being suffisantes
% (it correspond to implicants, but they are not necessary, since several clauses correspond to a disjunction of cases)
clause(N, NodeID, Val)  :-  possibleClause(N, NodeID, Val)  ;  clauseID(N) .



%---------------------------------
% Constrain the seach space :

%-----
% small restricction on how the clause can be chosen :
% if x is said to depend of nothin (clauseID(0)),
% then it cannot also be said to depend on something (clauseID(N); N > 0)
% -> if clauseID(0) has been picked, we can have only this one.
% -> if something elese than clauseID(0) has been picked, we cannot also have clauseID(0)
% -> it  is false to have clauseID(0) and another clause whose ID is > 0
:- clauseID(0) ; clauseID(N) ; N != 0.



%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% simplifaction :


%----
% Overview about the simplification rules :

%it is forbiden to generate C1 and C2 if C1 is included in C2.
impossible(C1, C2) :- pbsub(C1, C2)  ; clauseID(C1) ; clauseID(C2) ; C1 != C2.

% it is forbiden to generate c1 and C2 if C2 is a subset of C1 that differs only by 1 polarity
impossible(C1, C2) :- pbpolarity(C1, C2) ; isvariablesubsetof(C1, C2) ; clauseID(C1) ; clauseID(C2) ; C1 != C2.

% it is forbiden to generate an impossible couple of clauses
:- impossible(C1, C2) ; clauseID(C1) ; clauseID(C2).

% a couple that is not tagged impossible is possible :
possible(C1, C2) :- not impossible(C1, C2) ; not impossible(C2, C1) ; clauseID(C1) ; clauseID(C2) ; C1 != C2 .


% Detail about these simplification rules
%-----
% Constrain by subsomption stricte :

% /!\ Taha said :
%   - generating (AB  |  BCD) is ok
%   - but not (AB |  ABC)

% it is false to generate 2 combiInput c1 and c2
% of num arg n2 > n1
% if all the important element (the ones that are != 0) of c1 (the small one) are in c2.

pbsub(C1, C2):- clauseID(C1) ; clauseID(C2) ; C1 != C2 ;
  nbInput(C1, N1) ; nbInput(C2, N2) ; N1 < N2 ;
  clause(C2, NodeID, Val) : clause(C1, NodeID, Val), Val != 0.


%-----
% To remove (A | a)
  % Update 20200413 :
  % do not take this constraint
  % because it makes impossible :
  % . aB | Ab (xor)
  % . AB | ab
  % despite they should be here
  %-----
  % I thought it was uncessecessy
  % due to the simplification constraint
  % but seams that it is needed. (but perhaps not)
%:- clauseID(C1) ; clauseID(C2) ; C1 != C2 ;
%  clause(C1, NodeID, Val) : clause(C2, NodeID, -Val) .



%-----
% Use logical adjacency law ("loi d'adjacence logique") (n°30)
% 2 clauses are logically adjacent if they vary of only one litteral
% (which is direct in one clause and complemented in the other)
% This litteral can thus be eliminated from the expression of the function


isdiff(C1,C2, NodeID) :-  clauseID(C1) ; clauseID(C2); C1 != C2; nodeID(NodeID) ;
  clause(C2, NodeID, V2) ; clause(C1, NodeID, V1) ; V2 != V1 ; V2 != 0 ; V1 != 0 .


% /!\ diffcount does not take the zeros into account .
%    diffcount(11101, 0111-1) = 1
%    diffcount(1111, 110-1) = 1
diffcount(C1, C2, N):-  clauseID(C1) ; clauseID(C2); C1 != C2 ;
  N=#count{NodeID : isdiff(C1, C2, NodeID)} .


pbpolarity(C1, C2):- diffcount(C1, C2, 1) .


%-------------------
% subset constraint :
% C1 is a variable subset of C2 if all the element that are not 0 in C1 maps an element that is not 0 if C2
%issubsetof(C1, C2) :- clause(C2, NodeID, Val2) : clause(C1, NodeID, Val1) ;
%  clause(C1, NodeID, Val1) ; Val1 != 0 ;
%  clause(C2, NodeID, Val2) ; Val2 != 0 .

commonimportantvariables(C1, C2, NodeID) :-
  clauseID(C1) ; clauseID(C2) ; C1 != C2 ;  nodeID(NodeID) ;
  clause(C1, NodeID, Val1) ; clause(C2, NodeID, Val2); Val1 != 0 ; Val2 != 0  .

isvariablesubsetof(C1, C2) :-
  clauseID(C1) ; clauseID(C2) ;
  NI=#count{NodeID : commonimportantvariables(C1, C2, NodeID)} ;
  nbInput(C1, NI) .


%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Constrain the generation by looking at the PKN :

% It is false that the choice of a clause uses parents that require (-> Val != 0) interaction that are not described in the PKN
interactionNeeded(NodeID, x, Val):- clause(N, NodeID, Val) ;  Val!=0.
:- interactionNeeded(NodeID, x, Val) ; not pkn(NodeID, x, Val).

% interactionNeeded(N, NodeID, x, Val):- clause(N, NodeID, Val) ;  Val!=0.
% clauseUNSAT(N) :- clauseID(N); interactionNeeded(N, NodeID, x, Val) ; not pkn(NodeID, x, Val).
% interactionUNSAT(N, NodeID, x, Val) :- clauseID(N); interactionNeeded(N, NodeID, x, Val) ; not pkn(NodeID, x, Val).
% #show .
% #show interactionUNSAT/4.
% #show interactionNeeded/4.
% :- clauseUNSAT(N) ; clauseID(N)

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Constrain the generation by looking at the observations :

%---------------
% cube 'cst' can be chosen if obsBinarized of x always the same,
clauseID(0)  :- obsBinarized(T, x, 1) : time(T) .
constant(1) :- obsBinarized(T, x, 1) : time(T) .
clauseID(0)  :- obsBinarized(T, x, -1) : time(T) .
constant(-1)  :- obsBinarized(T, x, -1) : time(T) .
% or if no other no other cube has been found...




% a clause is said to be compatible whith an observation at time T if all its important elements (those for which val != 0)
% have been observed at this time T
compatible(T, ClauseID) :- obsBinarized(T, NodeID, Val) : clause(ClauseID, NodeID, Val), Val != 0 , ClauseID != 0; time(T); clauseID(ClauseID); ClauseID!= 0.
% Note : ClauseID == 0 will be compatible with all the time step since "all" of its possibleClause(0, NodeID, Val) such that Val != 0 (there are none) are mapping  obsBinarized(T, NodeID, Val)
% so we exclude it


nbCompatibleClause(T, Count) :- Count = #count {ClauseID : compatible(T, ClauseID), time(T)} ; time(T).


% 2 timepoints are the same binariized configuration if they present
continuousduplicate(T) :- obsBinarized(T-1, N, V) : obsBinarized(T, N, V); time(T) .
% get all the consecutive duplicate of a time T
% = all the timesteps following T whch have the same configuration, if no time step inbetween has a different configuration :
% Tc is a consecutive duplicate of T is they have the same config, and if there is not a time Tb which have another
% consecutivedeplicate(T, Tc) :- obsBinarized(Tc, N, V) : obsBinarized(T, N, V),  time(T), time(Tc) ; not obsBinarized(Tb, N, V) : obsBinarized(T, N, V), time(Tb), Tb > T, T<Tc. 
% if T is an unexplained timestep, find the max continuous val among all the consecutive duplicates of T :
% maxvalue_afterUnexplained(T, V) : unexplained(T) .
#show continuousduplicate/1.

% pbdynamic at time T if T is not a duplicate of the binarized observation at T-1 and:
% - x observed inactivated at time T despite (at least) one of the cube amoung the chosen ones were observed at t-1
%   -> despite having nbCompatibleClause(T-1, Count); Count > 0 .
pbDynamic_nonactivation(T) :-  obsBinarized(T, x, -1); nbCompatibleClause(T - 1, Count) ; Count > 0 ; not continuousduplicate(T) .
% - x observed activated at time T despite no cube among the chosen ones were observed at t-1
%   -> despite having nbCompatibleClause(T-1, Count); Count == 0 .
pbDynamic_unexplainedactivation(T) :-  obsBinarized(T, x, 1); nbCompatibleClause(T - 1, Count) ; Count == 0  ; not continuousduplicate(T).


pbDynamic(T) :- pbDynamic_nonactivation(T) .
pbDynamic(T) :- pbDynamic_unexplainedactivation(T) .


% special case for clauseID 0 ,
% since no compatible(T, 0) will be generated, no pbDynamic would be generated
% thus, special rule :
% if chosen clause is 0 : the pbDynamic happens to all the times (exept the first one ???)
pbDynamic(T) :- clauseID(0) ; time(T).

numberof_pbDynamic(C) :- C = #count { T : pbDynamic(T)}.


%---------------
% It is false that the choixe of an inputCombi generates input that, when observed in the time serie at time T, do not give an activation of x at time T+1.
% -> Remove the inputCompi that did not give a positive reaction from x.
% If the values given in an inputCombi have been observed in the time serie, it is false that the resulting obseation of x gave 0.
% It is false to have a time T where x was eval to 0 (-> encoded as -1) and where its parents
% had the val of verity that are said by ASP to be important
% -> if all the important var val are obseverd at time T, it is false to have x = 0
%pbDynamic_countrerexample(N, T) :- obsBinarized(T-1, NodeID, Val) : clause(N, NodeID, Val) , Val != 0 ;
%  obsBinarized(T, x, -1) ; clauseID(N) ;
%  T > 0  ; % do not take the first observation into account since we do not have nowledge about the value of the parent of x at the timestep before
%  N != 0 % do not take the clauseID(0) into account
%.        % because for this one, it is always true that all its elements that are not important (the one for which Val != 0) correspond to an observation
         %  something : nothing is always true
%:- pbDynamic_countrerexample(N, T).

% special case : if the chose cube is 'cst', then we consider having a pbDynamic_countrerexample(0, T) for the clauseID(0) at time T
% every time the obsBinarized of x changes sign.
% Note that no pbDynamic_countrerexample will in any case be generated if node x has no parent, since the knowledge file will contains only clauseID(0) and nothing else (so no obsBinarized predicated either)
%pbDynamic_countrerexample(0, T) :- obsBinarized(T-1, x, Val) ; obsBinarized(T, x, -Val) ; clauseID(0).
%
% instead :
% pbDynamic_countrerexample at all the time step so the error taken into acount is the average of the obs to the threasold
%pbDynamic_countrerexample(0, T) :- clauseID(0) ; time(T).


% compte pour combien de pas de temps il y a eu un pb de contre example.
% avant c'etait :
%numberof_pbDynamic_countrerexample(C) :- C = #count { clauseID(N) , time(T) : pbDynamic_countrerexample(N,T) }.
% mais en fait, on ne veut pas distinguer les pas de temps pour plusieurs clause
% sinon ça pénalise le nombre de clause 2 fois :
% une fois ici, pour un temps T qui est potentielement de la grosse merde
% et une fois pour la deuxiem optimisation qui minimise le nombre de clause
% donc ca devient juste :
%numberof_pbDynamic_countrerexample(C) :- C = #count {time(T) : pbDynamic_countrerexample(N,T) }.
% ou alors on compte pour chaque clause, mais apres on minimise pas le nombre de clause


%---------------
% The activation of x need to be explain by at least one clause :

% It is false to have x activated at a time T
% but to have no clause present at T-1
% that explain this activation
% Exemple :
%   -----------------------------------------------
%   <A> and <B> at time T ; x at time T +1
%     ab 0  <- x = 0 so cube (a = -1 et b = -1) cannot be true
%     Ab 1  <- x = 1 so either A is True, or b or Ab
%     aB 1  <- x = 1 so either a is True, or B or aB
%     AB 1  <- x = 1 so either A is True, or B, or AB
%   -----------------------------------------------
%   ==> The answer set is constituted of 2 clauses : the clause A and the clause B.
%   ==> The disjunction between these 2 clause give the min DNF A V B
% -> x True at time T implies that at least one cube generated by ASP expaline this activation
% -> if x is True at time T, it is false to not have a clause such that
% all the elements of this clause has been observed at time T-1:
%   :- obsBinarized(T, x, 1) ; not clauseID(N) ; obsBinarized(T-1, NodeID, Val) : clause(N, NodeID, Val), N>0.
% observing x True implies that at least one of the clause to be such that akk its elements have been observed at T -1 :
%   1{obsBinarized(T-1, NodeID, Val) : clause(C, NodeID, Val), clauseID(C)} :- obsBinarized(T, x, 1).


% Example :
%   -----------------------------------------------
%   if x = 1 at time T2, it is required that at least one clause compatible whith time T1 has been chosen :
%   The compatible clause with the obs at time T1 are :  a ; b; ab ; nothing. (id : 0, 8, 4, 2)
%   obsBinarized(1, a, -1). obsBinarized(1, b, -1).
%   -----------------------------------------------

% if x = 1 at time T, we have to select at least one clause among those compabible with the obs at T-1 :
%(exept if T = 0, because there is no knowledge about the compatible clause at T-1)
%compatible(T, C) :- obsBinarized(T, NodeID, Val) : possibleClause(C, NodeID, Val), Val != 0 ; time(T); possibleClauseID(C) .
% because x could be considered activated before its imput,
%   (exemple in the case where X(t) = A(t-1) +- error)
% we cannot apply the following rule :
%1{clauseID(C): compatible(T-1, C) } :- obsBinarized(T, x, 1) ; T > 0.
% also, since we now take into account the MAE, we wight not need such a strict rule anymore...
% instead, consider the time step to be a problematic time step so it can be sum with the errors.
%   -> generate a pbDynamic_countrerexample(for clause N at time T) if x was activated while none of the chosen clause could explain this activation.


%=============================================================================
% optimization :

% We do not limit the number of cube anymore,
% but the total number of elements used across the complete boolean expression

% to limit the number of cubes that are necessary to solve the probleme
% without priority :
    % we count 1 for each clause(ID)
    % -> it minimize the number of clause(ID)
    %#minimize{1, ID : clauseID(ID)}.
% with priority :
    % we count 1 for each clause(ID)
    % we minimize this score with a priority of 1 -> less than the priority 2
    %#minimize{1@1 , ID: clauseID(ID)}.

nb_element(S):- S=#sum{N,C: nbInput(C, N), clauseID(C)} . % N element in clause C
#minimize{S@1 : nb_element(S)}.

%=============================================================================
% What to print ?

numberofcubes(N):- N=#count{ID : clauseID(ID)} .

#show .
#show pbDynamic/1.
#show numberofcubes/1.
#show clauseID/1 .
#show clause/3 .
%#show compatible/2 .
#show numberof_pbDynamic/1.
#show nb_element/1 .
#show nbtime/1.
#show constant/1.
