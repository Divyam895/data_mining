% facts

father(suman,swap).
father(suman,prashant).
father(suman,kartik).

mother(alice,swap).
mother(alice,prashant).
mother(alice,kartik).


% sum
sum:-
	write('Enter first number: '),read(A),nl,
	write('Enter second number: '),read(B),nl,
	sum(A,B,C),
	write('The Sum is '),
	write(C).

% max
max:-
	write('Enter first number'),read(A),nl,
	write('Enter second number'),read(B),nl,
	max(A,B).


%factorial
fact:-
	write('Enter number: '),read(A),nl,
	fact(A,F),
	write('The factorial is '),
	write(F),nl.
fact(0,1).
fact(N,F):-N>0,N1 is N-1,fact(N1,F1),F is N*F1.

%rules
sum(X,Y,Z):-Z is X+Y.
max(X,Y):-X>=Y,write('The maximum is '),write(X),!.
max(X,Y):-X<Y,write('The maximum is '),write(Y).

%concatenate lists
conc([],L,L).
conc([H|T],L,[H|R]):-
	conc(T,L,R).

%reverse list
rev([],[]).
rev([H|T],R):-
	rev(T,R1),
	conc(R1,[H],R).

%sum of list
sumLi([],0).
sumLi([H|T],S):-
	sumLi(T,S1),
	S is H+S1.

%remove nth element from list
delete(1,[_|T],T).
delete(N,[H|T],[H|R]):-
	N>1,
	N1 is N-1,
	delete(N1,T,R).

%fibonacci series
generate_fib(0,0).
generate_fib(1,1).

generate_fib(N,T):-
    N>1,
    N1 is N-1,
    N2 is N-2,
    generate_fib(N1,T1),
    generate_fib(N2,T2),
    T is T1+T2.

%power of a number
power(_,0,1).

power(Num,Pow,Ans):-
    Pow>0,
    P1 is Pow-1,
    power(Num,P1,A1),
    Ans is Num*A1.

%multiplication
multi(_,0,0).

multi(N1,N2,R):-
    N2>0,
    N3 is N2-1,
    multi(N1,N3,R1),
    R is N1+R1.

%membership of an element
memb(X,[X|_]).

memb(X,[_|T]):-
    memb(X,T).

%even length
evenlength([]).

evenlength([_,_|T]):-
    evenlength(T).

%odd length
oddlength([_]).

oddlength([_,_|T]):-
    oddlength(T).

%maximum element in list
maxlist([X],X).

maxlist([H|T],M):-
    maxlist(T,M1),
    (H>=M1 -> M=H ; M=M1).

%insert element in list
insert(I,1,L,[I|L]).

insert(I,N,[H|T],[H|R]):-
    N>1,
    N1 is N-1,
    insert(I,N1,T,R).
